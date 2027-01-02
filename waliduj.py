#!/usr/bin/env python3
"""Walidacja struktury i deklarowanej liczby słów plików teksty/*.md."""

from __future__ import annotations

import re
import sys
import argparse
import csv
import hashlib
import json
import unicodedata
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path


SECTION_HEADING = "## Tekst do testu"
NUMBER_RE = re.compile(r"^(\d+)(?:-|\.)")
DECLARED_RE = re.compile(r"(?<!\d)(\d+)\s+s(?:łowa|łowo|łów|lowa|lowo|low)\b", re.IGNORECASE)
RESULT_RE = re.compile(r"\b(Human Written|Mostly Human|Possibly human|AI Generated|AI Detected|Possibly AI)\b")
DATE_RE = re.compile(r"^- (\d{4}-\d{2}-\d{2}):")
ENTRY_RE = re.compile(r"(?:tekst\s+)?(\d{3})(?:\s|[-,])", re.IGNORECASE)
VERDICT_LEVELS = {
    "Human Written": 0,
    "Mostly Human": 1,
    "Possibly human": 2,
    "Possibly AI": 3,
    "AI Detected": 4,
    "AI Generated": 5,
}


def extract_test_text(markdown: str) -> str | None:
    """Return content under the exact test heading up to the next heading."""
    lines = markdown.splitlines()
    for index, line in enumerate(lines):
        if line.strip() == SECTION_HEADING:
            content = []
            for following in lines[index + 1 :]:
                if re.match(r"^#{1,6}\s", following):
                    break
                content.append(following)
            return "\n".join(content).strip()
    return None


def count_words(text: str) -> int:
    """Count whitespace tokens that contain at least one letter or digit."""
    return sum(bool(re.search(r"\w", token, re.UNICODE)) for token in text.split())


def normalized_text_hash(text: str) -> str:
    """Hash case-folded text with punctuation and whitespace normalized."""
    normalized = unicodedata.normalize("NFKC", text).casefold()
    normalized = " ".join(re.findall(r"\w+", normalized, flags=re.UNICODE))
    return hashlib.sha256(normalized.encode("utf-8")).hexdigest()


def declared_counts(path: Path, markdown: str) -> list[int]:
    filename_count = re.search(r"-(\d+)$", path.stem)
    values = [int(filename_count.group(1))] if filename_count and int(filename_count.group(1)) >= 100 else []
    title = next((line for line in markdown.splitlines() if line.startswith("# ")), "")
    for match in DECLARED_RE.finditer(title):
        # "wydluzony o 10 slow" to delta, nie deklarowana dlugosc calosci.
        if title[: match.start()].rstrip().endswith(" o"):
            continue
        values.append(int(match.group(1)))
    return list(dict.fromkeys(values))


def validate(directory: Path) -> tuple[list[str], list[str], int]:
    errors: list[str] = []
    warnings: list[str] = []
    files = sorted(directory.glob("*.md"))
    by_number: dict[int, list[Path]] = {}
    by_content: dict[str, list[Path]] = {}

    for path in files:
        match = NUMBER_RE.match(path.name)
        if match:
            by_number.setdefault(int(match.group(1)), []).append(path)

        markdown = path.read_text(encoding="utf-8")
        test_text = extract_test_text(markdown)
        declares_section = "Tekst do testu" in markdown
        if test_text is None:
            if declares_section:
                errors.append(f"{path}: deklaruje sekcję, ale jej brak")
            continue

        actual = count_words(test_text)
        by_content.setdefault(normalized_text_hash(test_text), []).append(path)
        expected_values = declared_counts(path, markdown)
        if expected_values and actual not in expected_values:
            expected = "/".join(map(str, expected_values))
            warnings.append(f"{path}: liczba słów {actual}, deklaracja {expected}")

    for number, paths in sorted(by_number.items()):
        # Dzien 1: ten sam numer z wariantami "modyfikacja" to celowy uklad
        # korpusu (oryginal + modyfikacje), nie duplikat. Blad tylko, gdy
        # wiecej niz jeden plik pod numerem nie jest modyfikacja.
        bases = [p for p in paths if "modyfikacja" not in p.name]
        if len(bases) > 1:
            errors.append(f"duplikat numeru {number:03d}: " + ", ".join(p.name for p in paths))
    for paths in by_content.values():
        if len(paths) < 2:
            continue
        if any(re.search(r"(?:modyfikacja|powtorka)", path.stem, re.IGNORECASE) for path in paths):
            continue
        errors.append("duplikat treści: " + ", ".join(path.name for path in paths))
    return errors, warnings, len(files)


def file_report(directory: Path) -> dict[str, object]:
    """Return JSON-ready per-file validation details and aggregate diagnostics."""
    errors, warnings, count = validate(directory)
    files = []
    for path in sorted(directory.glob("*.md")):
        markdown = path.read_text(encoding="utf-8")
        body = extract_test_text(markdown)
        actual = count_words(body) if body is not None else None
        expected = declared_counts(path, markdown)
        file_errors = [message for message in errors if str(path) in message and ("deklaruje sekcję" in message or "duplikat" in message)]
        file_warnings = [message for message in warnings if str(path) in message]
        files.append({"path": path.name, "has_test_text": body is not None, "word_count": actual,
                      "declared_word_counts": expected, "errors": file_errors, "warnings": file_warnings})
    daily = []
    for day in corpus_statistics(directory.parent):
        daily.append({"date": day["date"], "count": day["count"], "verdicts": dict(day["verdicts"]),
                      "average_words": day["average_words"], "longest_human": day["longest_human"], "items": day["items"]})
    discrepancies = length_discrepancies(directory.parent)
    return {"files": files, "errors": errors, "warnings": warnings,
            "statistics": {"file_count": count, "error_count": len(errors), "warning_count": len(warnings),
                           "per_day": daily}, "length_discrepancies": discrepancies,
            "result_audit": result_audit(directory.parent)}


def result_audit(root: Path) -> dict[str, object]:
    """Check analysis result rows for duplicate labels and missing sample IDs.

    This checks the link between a reported result and its numbered pex/senis
    sample file; exact variant matching remains the job of length_discrepancies.
    """
    known_numbers = set()
    for path in sorted((root / "teksty").glob("*.md")):
        match = NUMBER_RE.match(path.name)
        if match:
            known_numbers.add(int(match.group(1)))

    rows: list[dict[str, object]] = []
    readme_dates = set(DATE_RE.findall((root / "README.md").read_text(encoding="utf-8"))) if (root / "README.md").exists() else set()
    for analysis in sorted(root.glob("ANALIZA-DZIEN-*.md")):
        lines = analysis.read_text(encoding="utf-8").splitlines()
        date_match = re.search(r"\d{4}-\d{2}-\d{2}", lines[0]) if lines else None
        if not date_match:
            continue
        day = date_match.group(0)
        if readme_dates and day not in readme_dates:
            continue
        for line in lines:
            if not line.startswith("|"):
                continue
            cells = [cell.strip() for cell in line.strip("|").split("|")]
            offset = 1 if cells and cells[0].isdigit() and len(cells) > 1 and re.match(r"\d{3}\b", cells[1]) else 0
            if len(cells) <= offset + 2 or not re.match(r"\d{3}\b", cells[offset]):
                continue
            number = int(cells[offset][:3])
            if not cells[offset + 2]:
                continue
            rows.append({"date": day, "path": cells[offset], "number": number,
                         "verdict": cells[offset + 2]})

    counts = Counter((str(row["date"]), str(row["path"]).casefold()) for row in rows)
    duplicates = [{"date": day, "path": path, "count": count}
                  for (day, path), count in sorted(counts.items()) if count > 1]
    missing = [row for row in rows if int(row["number"]) not in known_numbers]
    return {"result_count": len(rows), "distinct_sample_numbers": len({row["number"] for row in rows}),
            "duplicate_sample_rows": duplicates, "missing_sample_files": missing}


def corpus_statistics(root: Path) -> list[dict[str, object]]:
    """Aggregate dated result tables in ANALIZA files, with README as context."""
    observations: dict[str, dict[str, object]] = {}
    readme_dates = set(DATE_RE.findall((root / "README.md").read_text(encoding="utf-8"))) if (root / "README.md").exists() else set()
    corpus_files = {}
    for path in sorted((root / "teksty").glob("*.md")):
        match = NUMBER_RE.match(path.name)
        if match:
            corpus_files.setdefault(int(match.group(1)), []).append(path)
        # Confirm the same exact section the validator counts is present.
        extract_test_text(path.read_text(encoding="utf-8"))
    for analysis in sorted(root.glob("ANALIZA-DZIEN-*.md")):
        lines = analysis.read_text(encoding="utf-8").splitlines()
        first_line = lines[0] if lines else ""
        title_date = re.search(r"\d{4}-\d{2}-\d{2}", first_line)
        if not title_date:
            continue
        day_date = title_date.group(0)
        if readme_dates and day_date not in readme_dates:
            continue
        for line in lines:
            if not line.startswith("|"):
                continue
            cells = [cell.strip() for cell in line.strip("|").split("|")]
            if len(cells) < 4:
                continue
            # Days 2–7 put identifier, length and verdict in columns 0–2;
            # day 1 has a leading row index, so its data begins in columns 1–3.
            offset = 1 if cells[0].isdigit() and len(cells) > 1 and re.match(r"\d{3}\b", cells[1]) else 0
            if not re.match(r"\d{3}\b", cells[offset]):
                continue
            identifier = cells[offset]
            number_match = re.match(r"(\d{3})\s*(.*)", identifier)
            if not number_match:
                continue
            try:
                words = int(cells[offset + 1])
            except (ValueError, IndexError):
                continue
            verdict = cells[offset + 2] if len(cells) > offset + 2 else ""
            if not verdict:
                continue
            number, label = number_match.groups()
            if int(number) not in corpus_files:
                continue
            key = f"{day_date}:{identifier}"
            observations[key] = {"date": day_date, "verdict": verdict, "words": words, "path": identifier}

    grouped: dict[str, list[dict[str, object]]] = defaultdict(list)
    for item in observations.values():
        grouped[str(item["date"])].append(item)
    reports = []
    for day in sorted(grouped):
        items = grouped[day]
        verdicts = Counter(str(item["verdict"]) for item in items)
        human = [item for item in items if item["verdict"] == "Human Written"]
        reports.append({
            "date": day,
            "count": len(items),
            "verdicts": verdicts,
            "average_words": sum(int(item["words"]) for item in items) / len(items),
            "longest_human": max(human, key=lambda item: int(item["words"]), default=None),
            "items": items,
        })
    return reports


def length_verdict_trend(root: Path) -> list[dict[str, object]]:
    """Summarize the association between text length and verdict per day.

    Returns Spearman rank correlation (with average ranks for ties) and the
    mean word count at each verdict level. The measure is descriptive only.
    """
    reports = []
    for day in corpus_statistics(root):
        items = [item for item in day["items"] if item["verdict"] in VERDICT_LEVELS]
        if len(items) < 2:
            correlation = None
        else:
            word_ranks = _average_ranks([int(item["words"]) for item in items])
            verdict_ranks = _average_ranks([VERDICT_LEVELS[str(item["verdict"])] for item in items])
            correlation = _pearson(word_ranks, verdict_ranks)
        groups: dict[str, list[int]] = defaultdict(list)
        for item in items:
            groups[str(item["verdict"])].append(int(item["words"]))
        reports.append({
            "date": day["date"],
            "count": len(items),
            "spearman_length_verdict": correlation,
            "mean_words_by_verdict": {
                verdict: sum(lengths) / len(lengths)
                for verdict, lengths in sorted(groups.items(), key=lambda pair: VERDICT_LEVELS[pair[0]])
            },
        })
    return reports


def compare_days(root: Path) -> list[dict[str, object]]:
    """Compare each recorded day with the previous day in the corpus."""
    days = corpus_statistics(root)
    comparisons = []
    for previous, current in zip(days, days[1:]):
        old_verdicts = {key: value for key, value in previous["verdicts"].items() if key in VERDICT_LEVELS}
        new_verdicts = {key: value for key, value in current["verdicts"].items() if key in VERDICT_LEVELS}
        verdict_changes = {
            verdict: new_verdicts.get(verdict, 0) - old_verdicts.get(verdict, 0)
            for verdict in sorted(set(old_verdicts) | set(new_verdicts))
            if new_verdicts.get(verdict, 0) != old_verdicts.get(verdict, 0)
        }
        old_longest = previous["longest_human"]
        new_longest = current["longest_human"]
        comparisons.append({
            "from_date": previous["date"], "to_date": current["date"],
            "count_change": current["count"] - previous["count"],
            "average_words_change": current["average_words"] - previous["average_words"],
            "verdict_count_changes": verdict_changes,
            "longest_human_words_change": (
                int(new_longest["words"]) - int(old_longest["words"])
                if old_longest and new_longest else None
            ),
            "previous_longest_human": old_longest,
            "current_longest_human": new_longest,
        })
    return comparisons


def trend_report(root: Path) -> dict[str, object]:
    """Build a data-only trend report from recorded result tables and analyses."""
    days = corpus_statistics(root)
    daily = []
    for day in days:
        humans = [item for item in day["items"] if item["verdict"] == "Human Written"]
        # Result tables currently store verdict and length, not AI percentage.
        daily.append({"date": day["date"], "count": day["count"],
                      "best_human_written_words": max((int(item["words"]) for item in humans), default=None),
                      "best_human_written_path": max(humans, key=lambda item: int(item["words"]), default=None),
                      "ai_percent": None})
    all_human = [(int(item["words"]), str(day["date"]), str(item["path"]))
                 for day in days for item in day["items"] if item["verdict"] == "Human Written"]
    trend = length_verdict_trend(root)
    correlations = [{"date": item["date"], "count": item["count"],
                     "spearman_length_verdict": item["spearman_length_verdict"],
                     "ai_percent_correlation": None} for item in trend]
    # Detailed exchange outcomes are explicitly described in the dated analyses;
    # parse only numeric before/after claims and their named location.
    exchanges: Counter[str] = Counter()
    improvements: Counter[str] = Counter()
    for path in sorted(root.glob("ANALIZA-DZIEN-*.md")):
        text = path.read_text(encoding="utf-8")
        for line in text.splitlines():
            if not re.search(r"wymian", line, re.IGNORECASE) or not re.search(r"\d+%", line):
                continue
            location = next((name for name in ("środka", "ogona", "głowy", "jednej repliki")
                             if name in line.lower()), None)
            if not location:
                continue
            kind = "wymiana " + location
            exchanges[kind] += 1
            values = [int(value) for value in re.findall(r"AI\s+(\d+)%", line)]
            if re.search(r"(?:naprawi|obniż|usun\w*|popraw|lepsz)", line, re.IGNORECASE) and values:
                improvements[kind] += 1
    best = max(all_human, default=None)
    recommendation = {"target_words": None, "exchange_strategy": None, "justification": "Brak wystarczających liczbowych danych."}
    if all_human:
        target = best[0]
        # Determine exchange type with the most explicitly numeric improvements.
        if improvements:
            strategy, wins = improvements.most_common(1)[0]
            recommendation = {"target_words": target, "exchange_strategy": strategy,
                              "justification": f"Najlepszy Human Written ma {target} słów; opisano {wins} poprawy po strategii {strategy}."}
        else:
            recommendation = {"target_words": target, "exchange_strategy": None,
                              "justification": f"Najlepszy zapis Human Written miał {target} słów; dane nie zawierają porównywalnych liczbowych wyników wymian."}
    return {"days": daily,
            "overall_best_human_written": ({"date": best[1], "path": best[2], "words": best[0]} if best else None),
            "length_ai_correlation": correlations,
            "exchange_improvements": [{"strategy": name, "described_cases": exchanges[name],
                                       "improvements": improvements[name]} for name in sorted(exchanges)],
            "recommendation": recommendation}


def write_trend_csv(root: Path, output) -> None:
    """Write recorded per-sample trend observations as CSV."""
    writer = csv.writer(output)
    writer.writerow(("dzien", "plik", "slowa", "wynik_ai_procent"))
    for day in sorted(corpus_statistics(root), key=lambda item: item["date"]):
        for item in day["items"]:
            writer.writerow((day["date"], item.get("path"), item.get("words"),
                             item.get("ai_percent")))


def print_trend_report(report: dict[str, object]) -> None:
    print("Raport trendów")
    if not report["days"]:
        print("Brak dni z wynikami.")
    for day in report["days"]:
        best = day["best_human_written_path"]
        best_text = f"{best['path']} ({best['words']} słów)" if best else "brak"
        corr = report["length_ai_correlation"]
        correlation = next((x["spearman_length_verdict"] for x in corr if x["date"] == day["date"]), None)
        shown = "brak danych" if correlation is None else f"{correlation:+.3f}"
        print(f"{day['date']}: najlepszy Human Written: {best_text}; korelacja długość–werdykt (rho): {shown}; korelacja z AI%: brak danych")
    overall = report["overall_best_human_written"]
    print("Najlepszy wynik ogółem: " + (f"{overall['path']} — {overall['words']} słów ({overall['date']})" if overall else "brak"))
    if report["exchange_improvements"]:
        print("Wymiany: " + "; ".join(f"{x['strategy']}: poprawa {x['improvements']}/{x['described_cases']}" for x in report["exchange_improvements"]))
    rec = report["recommendation"]
    print(f"Następny test: {rec['target_words'] if rec['target_words'] is not None else 'brak celu'} słów; strategia: {rec['exchange_strategy'] or 'brak danych'} — {rec['justification']}")


def length_discrepancies(root: Path, tolerance: int = 0) -> list[dict[str, object]]:
    """Find analysis table word counts that differ from the matching corpus text.

    A nonnegative tolerance can be used when the analysis and validator use
    slightly different tokenization conventions.
    """
    if tolerance < 0:
        raise ValueError("tolerance must be nonnegative")
    corpus: dict[int, list[tuple[Path, int]]] = defaultdict(list)
    for path in sorted((root / "teksty").glob("*.md")):
        match = NUMBER_RE.match(path.name)
        body = extract_test_text(path.read_text(encoding="utf-8"))
        if match and body is not None:
            corpus[int(match.group(1))].append((path, count_words(body)))

    discrepancies = []
    for day in corpus_statistics(root):
        for item in day["items"]:
            match = re.match(r"(\d{3})\b", str(item["path"]))
            if not match or int(match.group(1)) not in corpus:
                continue
            candidates = corpus[int(match.group(1))]
            label = str(item["path"])
            # Prefer a filename stem whose normalized words match the table label.
            normalized_label = normalized_text_hash(label)
            exact = [entry for entry in candidates if normalized_text_hash(entry[0].stem) == normalized_label]
            if len(exact) == 1:
                selected = exact[0]
            elif len(candidates) == 1:
                selected = candidates[0]
            else:
                discrepancies.append({"date": day["date"], "path": label, "filename": None,
                                      "recorded_words": int(item["words"]), "actual_words": None,
                                      "difference": None, "issue": "niejednoznaczne dopasowanie",
                                      "candidates": [entry[0].name for entry in candidates]})
                continue
            filename, actual = selected[0].name, selected[1]
            recorded = int(item["words"])
            difference = recorded - actual
            if abs(difference) > tolerance:
                discrepancies.append({"date": day["date"], "path": item["path"], "filename": filename,
                                      "recorded_words": recorded, "actual_words": actual,
                                      "difference": difference, "issue": "rozbieżna liczba słów"})
    return discrepancies


def _average_ranks(values: list[int]) -> list[float]:
    ordered = sorted(enumerate(values), key=lambda pair: pair[1])
    ranks = [0.0] * len(values)
    start = 0
    while start < len(ordered):
        end = start + 1
        while end < len(ordered) and ordered[end][1] == ordered[start][1]:
            end += 1
        average = (start + 1 + end) / 2
        for index, _ in ordered[start:end]:
            ranks[index] = average
        start = end
    return ranks


def _pearson(left: list[float], right: list[float]) -> float | None:
    left_mean, right_mean = sum(left) / len(left), sum(right) / len(right)
    numerator = sum((x - left_mean) * (y - right_mean) for x, y in zip(left, right))
    left_sum = sum((x - left_mean) ** 2 for x in left)
    right_sum = sum((y - right_mean) ** 2 for y in right)
    denominator = (left_sum * right_sum) ** 0.5
    return numerator / denominator if denominator else None


def print_statistics(root: Path) -> None:
    reports = corpus_statistics(root)
    print("Statystyki korpusu (wyniki jawnie zapisane w README.md / ANALIZA-*.md)")
    if not reports:
        print("Brak odczytanych wpisów wyników.")
        return
    for report in reports:
        counts = ", ".join(f"{name}: {count}" for name, count in sorted(report["verdicts"].items())) or "brak"
        human = report["longest_human"]
        human_text = f"{human['path']} ({human['words']} słów)" if human else "brak"
        average = report["average_words"]
        print(f"{report['date']}: teksty z wynikiem {report['count']}; werdykty: {counts}; średnia długość: {average:.1f} słów; najdłuższy Human Written: {human_text}")


def print_day_comparison(root: Path) -> None:
    comparisons = compare_days(root)
    if not comparisons:
        print("Za mało dni z wynikami do porównania.")
        return
    for item in comparisons:
        verdicts = ", ".join(
            f"{name} {change:+d}" for name, change in item["verdict_count_changes"].items()
        ) or "bez zmian"
        longest = item["longest_human_words_change"]
        longest_text = "brak porównania" if longest is None else f"{longest:+d} słów"
        print(f"{item['from_date']} → {item['to_date']}: wyniki {item['count_change']:+d}; "
              f"średnia długość {item['average_words_change']:+.1f}; werdykty: {verdicts}; "
              f"najdłuższy Human Written: {longest_text}")


def print_length_discrepancy(item: dict[str, object]) -> None:
    """Show either a numerical discrepancy or an unresolved sample match."""
    if item["issue"] == "rozbieżna liczba słów":
        print(f"ROZJAZD: {item['date']}: {item['path']} ({item['filename']}): "
              f"tabela {item['recorded_words']}, tekst {item['actual_words']} ({item['difference']:+d})")
    else:
        print(f"NIEJEDNOZNACZNE: {item['date']}: {item['path']}: {', '.join(item['candidates'])}")


def write_length_discrepancies_csv(root: Path, output) -> None:
    """Write numerical discrepancies and unresolved matches as CSV."""
    writer = csv.writer(output)
    writer.writerow(("dzien", "etykieta", "plik", "slowa_tabela", "slowa_tekst",
                     "roznica", "problem", "kandydaci_json"))
    for item in length_discrepancies(root):
        candidates = item.get("candidates")
        writer.writerow((item["date"], item["path"], item["filename"],
                         item["recorded_words"], item["actual_words"], item["difference"],
                         item["issue"], json.dumps(candidates, ensure_ascii=False) if candidates is not None else ""))


def main() -> int:
    root = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description="Walidacja i statystyki korpusu")
    parser.add_argument("--statystyki", action="store_true", help="pokaż statystyki wyników korpusu per dzień")
    parser.add_argument("--porownaj-dni", action="store_true", help="porównaj statystyki kolejnych dni wyników")
    parser.add_argument("--trend-dlugosci", action="store_true", help="pokaż trend długości tekstu względem poziomu werdyktu")
    parser.add_argument("--rozbieznosci-dlugosci", action="store_true", help="wykryj różnice długości z tabel wyników względem treści")
    parser.add_argument("--rozbieznosci-dlugosci-csv", metavar="PLIK", help="zapisz rozbieżności długości jako CSV; - oznacza stdout")
    parser.add_argument("--audyt-wynikow", action="store_true", help="sprawdź powtórzone wpisy i brakujące pliki próbek w tabelach wyników")
    parser.add_argument("--raport-trendow", action="store_true", help="pokaż zbiorczy raport trendów wyników")
    parser.add_argument("--raport-trendow-csv", metavar="PLIK", help="zapisz wyniki trendów jako CSV; - oznacza stdout")
    parser.add_argument("--json", action="store_true", help="wypisz maszynowy raport JSON")
    args = parser.parse_args()
    if args.rozbieznosci_dlugosci_csv is not None:
        if args.rozbieznosci_dlugosci_csv == "-":
            write_length_discrepancies_csv(root, sys.stdout)
        else:
            with open(args.rozbieznosci_dlugosci_csv, "w", encoding="utf-8", newline="") as output:
                write_length_discrepancies_csv(root, output)
        return 0
    if args.raport_trendow_csv is not None:
        if args.raport_trendow_csv == "-":
            write_trend_csv(root, sys.stdout)
        else:
            with open(args.raport_trendow_csv, "w", encoding="utf-8", newline="") as output:
                write_trend_csv(root, output)
        return 0
    if args.raport_trendow:
        report = trend_report(root)
        if args.json:
            print(json.dumps(report, ensure_ascii=False, indent=2))
        else:
            print_trend_report(report)
        return 0
    if args.statystyki:
        print_statistics(root)
        return 0
    if args.porownaj_dni:
        print_day_comparison(root)
        return 0
    if args.trend_dlugosci:
        for day in length_verdict_trend(root):
            value = day["spearman_length_verdict"]
            shown = "brak" if value is None else f"{value:+.3f}"
            means = ", ".join(f"{name}: {average:.1f}" for name, average in day["mean_words_by_verdict"].items()) or "brak"
            print(f"{day['date']}: n={day['count']}; rho={shown}; średnia długość wg werdyktu: {means}")
        return 0
    if args.rozbieznosci_dlugosci:
        discrepancies = length_discrepancies(root)
        if not discrepancies:
            print("Brak rozbieżności długości.")
        for item in discrepancies:
            print_length_discrepancy(item)
        return 0
    if args.audyt_wynikow:
        audit = result_audit(root)
        print(f"Wpisy wyników: {audit['result_count']}; unikalne numery próbek: {audit['distinct_sample_numbers']}")
        for item in audit["duplicate_sample_rows"]:
            print(f"POWTÓRZONY WPIS: {item['date']}: {item['path']}, {item['count']} wiersze")
        for item in audit["missing_sample_files"]:
            print(f"BRAK PLIKU: {item['date']}: {item['path']}")
        if not audit["duplicate_sample_rows"] and not audit["missing_sample_files"]:
            print("Brak powtórzonych wpisów i brakujących plików próbek.")
        return 1 if audit["duplicate_sample_rows"] or audit["missing_sample_files"] else 0
    report = file_report(root / "teksty")
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 1 if report["errors"] else 0
    errors, warnings, count = report["errors"], report["warnings"], report["statistics"]["file_count"]
    print(f"Pliki: {count}")
    for warning in warnings:
        print(f"OSTRZEŻENIE: {warning}")
    for error in errors:
        print(f"BŁĄD: {error}")
    discrepancies = report["length_discrepancies"]
    for item in discrepancies:
        print_length_discrepancy(item)
    print(f"Ostrzeżenia: {len(warnings)}; rozjazdy długości: {len(discrepancies)}; błędy strukturalne: {len(errors)}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
