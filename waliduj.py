#!/usr/bin/env python3
"""Walidacja struktury i deklarowanej liczby słów plików teksty/*.md."""

from __future__ import annotations

import re
import sys
import argparse
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path


SECTION_HEADING = "## Tekst do testu"
NUMBER_RE = re.compile(r"^(\d+)(?:-|\.)")
DECLARED_RE = re.compile(r"(?<!\d)(\d+)\s+s(?:łowa|łowo|łów|lowa|lowo|low)\b", re.IGNORECASE)
RESULT_RE = re.compile(r"\b(Human Written|Mostly Human|Possibly human|AI Generated|AI Detected|Possibly AI)\b")
DATE_RE = re.compile(r"^- (\d{4}-\d{2}-\d{2}):")
ENTRY_RE = re.compile(r"(?:tekst\s+)?(\d{3})(?:\s|[-,])", re.IGNORECASE)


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
    return errors, warnings, len(files)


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


def main() -> int:
    root = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description="Walidacja i statystyki korpusu")
    parser.add_argument("--statystyki", action="store_true", help="pokaż statystyki wyników korpusu per dzień")
    args = parser.parse_args()
    if args.statystyki:
        print_statistics(root)
        return 0
    errors, warnings, count = validate(root / "teksty")
    print(f"Pliki: {count}")
    for warning in warnings:
        print(f"OSTRZEŻENIE: {warning}")
    for error in errors:
        print(f"BŁĄD: {error}")
    print(f"Ostrzeżenia: {len(warnings)}; błędy strukturalne: {len(errors)}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
