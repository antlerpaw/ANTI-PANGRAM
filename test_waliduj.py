import unittest
import csv
import io
import json
import tempfile
from pathlib import Path
from unittest.mock import patch

import waliduj

from waliduj import compare_days, count_words, corpus_statistics, declared_counts, extract_test_text, file_report, length_discrepancies, length_verdict_trend, normalized_text_hash, result_audit, trend_report, validate


class CountWordsTests(unittest.TestCase):
    def test_ignores_punctuation_only_tokens(self):
        self.assertEqual(count_words("Ala ma - — ... kota!"), 3)

    def test_counts_whitespace_separated_tokens(self):
        self.assertEqual(count_words("jeden\tdwa\ntrzy"), 3)


class ParsingTests(unittest.TestCase):
    def test_extracts_section_until_next_heading(self):
        source = "# Nagłówek\n## Tekst do testu\nAla ma kota.\n## Analiza\nKoniec"
        self.assertEqual(extract_test_text(source), "Ala ma kota.")

    def test_missing_section_returns_none(self):
        self.assertIsNone(extract_test_text("# Nagłówek\nTreść"))

    def test_delta_in_title_is_not_declared_length(self):
        path = Path("030-glowa-015-plus-10.md")
        self.assertEqual(declared_counts(path, "# Tekst 030, 022 wydłużony o 10 słów"), [])

    def test_reads_count_from_title_and_filename(self):
        path = Path("071-scena-156.md")
        self.assertEqual(declared_counts(path, "# Tekst 071, 150 słów"), [156, 150])

    def test_normalized_hash_ignores_case_punctuation_and_spacing(self):
        self.assertEqual(normalized_text_hash("Zażółć, gęślą!"), normalized_text_hash("ZAŻÓŁĆ gęślą"))


class ValidationTests(unittest.TestCase):
    def test_duplicate_content_is_reported(self):
        with tempfile.TemporaryDirectory() as temporary:
            directory = Path(temporary)
            for name, body in (("001-a.md", "Ala ma kota."), ("002-b.md", "ALA, ma\nkota!")):
                (directory / name).write_text(f"# Tytuł\n## Tekst do testu\n{body}\n", encoding="utf-8")
            errors, warnings, count = validate(directory)
            self.assertEqual(count, 2)
            self.assertFalse(warnings)
            self.assertTrue(any(error.startswith("duplikat treści:") for error in errors))

    def test_known_modification_variant_is_exempt(self):
        with tempfile.TemporaryDirectory() as temporary:
            directory = Path(temporary)
            for name in ("001-baza.md", "002-modyfikacja-1.md"):
                (directory / name).write_text("# Tytuł\n## Tekst do testu\nPex i senis.\n", encoding="utf-8")
            errors, _, _ = validate(directory)
            self.assertFalse(any("duplikat treści" in error for error in errors))

    def test_known_repeat_variant_is_exempt(self):
        with tempfile.TemporaryDirectory() as temporary:
            directory = Path(temporary)
            for name in ("015-dialog.md", "020-powtorka-015.md"):
                (directory / name).write_text("# Tytuł\n## Tekst do testu\nPex i senis.\n", encoding="utf-8")
            errors, _, _ = validate(directory)
            self.assertFalse(any("duplikat treści" in error for error in errors))

    def test_json_report_has_files_diagnostics_and_daily_statistics(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "teksty").mkdir()
            (root / "teksty" / "001-probka.md").write_text("# Tytuł\n## Tekst do testu\nPex i senis.\n", encoding="utf-8")
            report = file_report(root / "teksty")
            self.assertEqual(report["statistics"]["file_count"], 1)
            self.assertEqual(report["files"][0]["path"], "001-probka.md")
            self.assertEqual(report["statistics"]["per_day"], [])


class StatisticsTests(unittest.TestCase):
    def _trend_fixture(self, root, days=1):
        (root / "teksty").mkdir()
        for identifier in ("001", "002", "003"):
            (root / "teksty" / f"{identifier}-probka.md").write_text(
                "# Tekst\n## Tekst do testu\nPróbka testowa.\n", encoding="utf-8")
        for index in range(days):
            day = f"2027-01-0{index + 1}"
            rows = ("| 001 próbka | 120 | Human Written | x |\n"
                    "| 002 próbka | 150 | AI Generated | x |\n"
                    "| 003 próbka | 180 | Mostly Human | x |\n")
            (root / f"ANALIZA-DZIEN-{index + 1}.md").write_text(
                f"# Dzień {index + 1} ({day})\n| Tekst | Słowa | Werdykt | x |\n|---|---:|---|---|\n{rows}", encoding="utf-8")

    def test_trend_report_synthetic_data(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self._trend_fixture(root, days=2)
            report = trend_report(root)
            self.assertEqual(len(report["days"]), 2)
            self.assertEqual(report["overall_best_human_written"]["words"], 120)
            self.assertIsNone(report["length_ai_correlation"][0]["ai_percent_correlation"])
            self.assertEqual(report["recommendation"]["target_words"], 120)

    def test_trend_report_empty_data(self):
        with tempfile.TemporaryDirectory() as temporary:
            report = trend_report(Path(temporary))
            self.assertEqual(report["days"], [])
            self.assertIsNone(report["overall_best_human_written"])
            self.assertIsNone(report["recommendation"]["target_words"])

    def test_trend_report_one_day_has_daily_and_overall_best(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self._trend_fixture(root, days=1)
            report = trend_report(root)
            self.assertEqual(report["days"][0]["best_human_written_words"], 120)
            self.assertEqual(report["overall_best_human_written"]["date"], "2027-01-01")

    def test_trend_report_json_round_trip(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self._trend_fixture(root)
            report = trend_report(root)
            self.assertEqual(json.loads(json.dumps(report, ensure_ascii=False)), report)

    def test_trend_csv_file_has_sorted_rows_and_escapes_labels(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self._trend_fixture(root, days=2)
            analysis = root / "ANALIZA-DZIEN-1.md"
            analysis.write_text(analysis.read_text(encoding="utf-8").replace(
                "001 próbka", '001 próbka, "wariant"'), encoding="utf-8")
            target = root / "raport.csv"
            with patch.object(waliduj, "__file__", str(root / "waliduj.py")), \
                 patch("sys.argv", ["waliduj.py", "--raport-trendow-csv", str(target)]):
                self.assertEqual(waliduj.main(), 0)
            content = target.read_text(encoding="utf-8")
            self.assertIn('"001 próbka, ""wariant"""', content)
            rows = list(csv.reader(io.StringIO(content, newline="")))
            self.assertEqual(rows[0], ["dzien", "plik", "slowa", "wynik_ai_procent"])
            self.assertEqual(rows[1], ["2027-01-01", '001 próbka, "wariant"', "120", ""])
            self.assertEqual(len(rows), 7)
            self.assertEqual([row[0] for row in rows[1:]], sorted(row[0] for row in rows[1:]))

    def test_trend_csv_stdout(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self._trend_fixture(root)
            output = io.StringIO(newline="")
            with patch.object(waliduj, "__file__", str(root / "waliduj.py")), \
                 patch("sys.argv", ["waliduj.py", "--raport-trendow-csv", "-"]), \
                 patch("sys.stdout", output):
                self.assertEqual(waliduj.main(), 0)
            rows = list(csv.reader(io.StringIO(output.getvalue(), newline="")))
            self.assertEqual(rows[0], ["dzien", "plik", "slowa", "wynik_ai_procent"])
            self.assertEqual(rows[1], ["2027-01-01", "001 próbka", "120", ""])
            self.assertEqual(len(rows), 4)

    def test_compares_adjacent_days_and_reports_changes(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "teksty").mkdir()
            for identifier, words in (("001", 2), ("002", 4), ("003", 8)):
                body = " ".join(["pex"] * words) + " i senis."
                (root / "teksty" / f"{identifier}-probka.md").write_text(
                    f"# Tekst\n## Tekst do testu\n{body}\n", encoding="utf-8")
            (root / "ANALIZA-DZIEN-1.md").write_text(
                "# Dzień 1 (2026-12-31)\n| Tekst | Słowa | Werdykt | x |\n|---|---:|---|---|\n"
                "| 001 próbka | 3 | Human Written | x |\n| 002 próbka | 5 | AI Generated | x |\n", encoding="utf-8")
            (root / "ANALIZA-DZIEN-2.md").write_text(
                "# Dzień 2 (2027-01-01)\n| Tekst | Słowa | Werdykt | x |\n|---|---:|---|---|\n"
                "| 001 próbka | 3 | Human Written | x |\n| 003 próbka | 9 | Mostly Human | x |\n", encoding="utf-8")
            result = compare_days(root)
            self.assertEqual(len(result), 1)
            self.assertEqual(result[0]["count_change"], 0)
            self.assertEqual(result[0]["average_words_change"], 2)
            self.assertEqual(result[0]["verdict_count_changes"], {
                "AI Generated": -1, "Mostly Human": 1})
            self.assertEqual(result[0]["longest_human_words_change"], 0)

    def test_compares_real_adjacent_days(self):
        root = Path(__file__).resolve().parent
        result = compare_days(root)
        self.assertEqual(len(result), 7)
        self.assertEqual(result[-1]["to_date"], "2027-01-01")
        self.assertEqual(result[-1]["longest_human_words_change"], 30)

    def test_result_audit_finds_duplicate_rows_and_orphan_sample_ids(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "teksty").mkdir()
            (root / "teksty" / "001-probka.md").write_text(
                "# Tekst\n## Tekst do testu\nPex i senis.\n", encoding="utf-8")
            (root / "README.md").write_text("# Korpus\n", encoding="utf-8")
            (root / "ANALIZA-DZIEN-1.md").write_text(
                "# Dzień 1 (2026-12-25)\n| Tekst | Słowa | Werdykt |\n|---|---:|---|\n"
                "| 001 próbka | 3 | Human Written |\n| 001 próbka | 3 | Human Written |\n"
                "| 009 brak | 4 | AI Generated |\n", encoding="utf-8")
            audit = result_audit(root)
            self.assertEqual(audit["result_count"], 3)
            self.assertEqual(audit["distinct_sample_numbers"], 2)
            self.assertEqual(audit["duplicate_sample_rows"], [
                {"date": "2026-12-25", "path": "001 próbka", "count": 2}])
            self.assertEqual(audit["missing_sample_files"][0]["path"], "009 brak")

    def test_finds_analysis_length_mismatch_and_respects_tolerance(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "teksty").mkdir()
            (root / "teksty" / "001-probka.md").write_text(
                "# Tekst\n## Tekst do testu\nAla ma kota.\n", encoding="utf-8")
            (root / "ANALIZA-DZIEN-1.md").write_text(
                "# Dzień 1 (2026-12-25)\n| Tekst | Słowa | Werdykt | x |\n|---|---:|---|---|\n"
                "| 001 próbka | 5 | Human Written | x |\n", encoding="utf-8")
            self.assertEqual(length_discrepancies(root), [{
                "date": "2026-12-25", "path": "001 próbka", "filename": "001-probka.md",
                "recorded_words": 5, "actual_words": 3, "difference": 2,
                "issue": "rozbieżna liczba słów",
            }])
            self.assertEqual(length_discrepancies(root, tolerance=2), [])

    def test_matches_variant_by_filename_and_reports_ambiguous_number(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "teksty").mkdir()
            for name, body in (("015-dialog.md", "Pex i senis."),
                               ("015-dialog-modyfikacja-1.md", "Pex i senis oraz test."),
                               ("020-probka.md", "Krótki tekst."),
                               ("020-powtorka-probka.md", "Dłuższy tekst.")):
                (root / "teksty" / name).write_text(
                    f"# Tekst\n## Tekst do testu\n{body}\n", encoding="utf-8")
            (root / "ANALIZA-DZIEN-1.md").write_text(
                "# Dzień 1 (2026-12-25)\n| Tekst | Słowa | Werdykt | x |\n|---|---:|---|---|\n"
                "| 015 dialog modyfikacja 1 | 4 | Human Written | x |\n"
                "| 020 nieznane | 2 | AI Generated | x |\n", encoding="utf-8")
            report = length_discrepancies(root)
            self.assertEqual(report[0]["filename"], "015-dialog-modyfikacja-1.md")
            self.assertEqual(report[1]["issue"], "niejednoznaczne dopasowanie")
            self.assertEqual(report[1]["candidates"], ["020-powtorka-probka.md", "020-probka.md"])

    def test_length_discrepancy_tolerance_must_be_nonnegative(self):
        with self.assertRaises(ValueError):
            length_discrepancies(Path("."), tolerance=-1)

    def test_discrepancy_cli_reports_ambiguous_and_numeric_matches(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "teksty").mkdir()
            for name in ("001-pierwszy.md", "001-drugi.md", "002-jeden.md"):
                (root / "teksty" / name).write_text(
                    "# Tekst\n## Tekst do testu\nPex i senis.\n", encoding="utf-8")
            (root / "ANALIZA-DZIEN-1.md").write_text(
                "# Dzień 1 (2026-12-25)\n"
                "| 001 nieznany | 3 | Human Written | x |\n"
                "| 002 jeden | 5 | Human Written | x |\n", encoding="utf-8")
            output = io.StringIO()
            with patch.object(waliduj, "__file__", str(root / "waliduj.py")), \
                 patch("sys.argv", ["waliduj.py", "--rozbieznosci-dlugosci"]), \
                 patch("sys.stdout", output):
                self.assertEqual(waliduj.main(), 0)
            self.assertIn("NIEJEDNOZNACZNE: 2026-12-25: 001 nieznany: 001-drugi.md, 001-pierwszy.md", output.getvalue())
            self.assertIn("ROZJAZD: 2026-12-25: 002 jeden (002-jeden.md): tabela 5, tekst 3 (+2)", output.getvalue())

    def test_discrepancy_cli_reports_empty_result(self):
        with tempfile.TemporaryDirectory() as temporary:
            output = io.StringIO()
            with patch.object(waliduj, "__file__", str(Path(temporary) / "waliduj.py")), \
                 patch("sys.argv", ["waliduj.py", "--rozbieznosci-dlugosci"]), \
                 patch("sys.stdout", output):
                self.assertEqual(waliduj.main(), 0)
            self.assertEqual(output.getvalue(), "Brak rozbieżności długości.\n")

    def test_discrepancy_csv_file_includes_both_issue_types(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "teksty").mkdir()
            for name in ('001-pierwszy, "a".md', "001-drugi.md", "002-jeden.md"):
                (root / "teksty" / name).write_text(
                    "# Tekst\n## Tekst do testu\nPex i senis.\n", encoding="utf-8")
            (root / "ANALIZA-DZIEN-1.md").write_text(
                "# Dzień 1 (2026-12-25)\n"
                '| 001 nieznany, "wariant" | 3 | Human Written | x |\n'
                "| 002 jeden | 5 | Human Written | x |\n", encoding="utf-8")
            target = root / "raport.csv"
            with patch.object(waliduj, "__file__", str(root / "waliduj.py")), \
                 patch("sys.argv", ["waliduj.py", "--rozbieznosci-dlugosci-csv", str(target)]):
                self.assertEqual(waliduj.main(), 0)
            with target.open(encoding="utf-8", newline="") as source:
                rows = list(csv.reader(source))
            self.assertEqual(rows[0], ["dzien", "etykieta", "plik", "slowa_tabela", "slowa_tekst",
                                       "roznica", "problem", "kandydaci_json"])
            self.assertEqual(rows[1][:7], ["2026-12-25", '001 nieznany, "wariant"', "", "3", "", "",
                                          "niejednoznaczne dopasowanie"])
            self.assertEqual(json.loads(rows[1][7]), ["001-drugi.md", '001-pierwszy, "a".md'])
            self.assertEqual(rows[2], ["2026-12-25", "002 jeden", "002-jeden.md", "5", "3", "2",
                                       "rozbieżna liczba słów", ""])

    def test_discrepancy_csv_stdout_empty_has_only_header(self):
        with tempfile.TemporaryDirectory() as temporary:
            output = io.StringIO(newline="")
            with patch.object(waliduj, "__file__", str(Path(temporary) / "waliduj.py")), \
                 patch("sys.argv", ["waliduj.py", "--rozbieznosci-dlugosci-csv", "-"]), \
                 patch("sys.stdout", output):
                self.assertEqual(waliduj.main(), 0)
            self.assertEqual(list(csv.reader(io.StringIO(output.getvalue(), newline=""))),
                             [["dzien", "etykieta", "plik", "slowa_tabela", "slowa_tekst",
                               "roznica", "problem", "kandydaci_json"]])

    def test_reads_fixture_analysis_table_and_keeps_missing_results_out(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "teksty").mkdir()
            for filename, content in (("001-probka.md", "# Tekst\n\n## Tekst do testu\nAla ma kota.\n"), ("002-probka.md", "# Tekst\n\n## Tekst do testu\nDwa słowa.\n")):
                (root / "teksty" / filename).write_text(content, encoding="utf-8")
            (root / "README.md").write_text("# Korpus\n", encoding="utf-8")
            (root / "ANALIZA-DZIEN-1.md").write_text(
                "# Dzień 1 (2026-12-25)\n\n"
                "| # | Tekst | Słowa | Werdykt | AI / Human |\n"
                "|---|---|---:|---|---|\n"
                "| 1 | 001 próbka | 4 | Human Written | 0% / 100% |\n"
                "| 2 | 002 próbka | 2 | AI Generated | 100% / 0% |\n",
                encoding="utf-8",
            )
            report = corpus_statistics(root)
            self.assertEqual(len(report), 1)
            self.assertEqual(report[0]["count"], 2)
            self.assertEqual(report[0]["verdicts"], {"Human Written": 1, "AI Generated": 1})
            self.assertEqual(report[0]["average_words"], 3)
            self.assertEqual(report[0]["longest_human"]["path"], "001 próbka")

    def test_reads_results_from_real_corpus(self):
        root = Path(__file__).resolve().parent
        reports = corpus_statistics(root)
        self.assertEqual(len(reports), 8)
        final_day = reports[-1]
        self.assertEqual(final_day["date"], "2027-01-01")
        self.assertEqual(final_day["count"], 8)
        self.assertEqual(final_day["longest_human"]["path"], "078 = 076 ogon")
        self.assertEqual(final_day["longest_human"]["words"], 222)

    def test_length_verdict_trend_reports_rank_association_and_group_means(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "teksty").mkdir()
            samples = (("001", "Human Written", 2), ("002", "Mostly Human", 4), ("003", "AI Generated", 8))
            for identifier, _, words in samples:
                body = " ".join(["token"] * words)
                (root / "teksty" / f"{identifier}-probka.md").write_text(
                    f"# Tekst\n## Tekst do testu\n{body}\n", encoding="utf-8")
            rows = "".join(f"| {identifier} próbka | {words} | {verdict} | x |\n" for identifier, verdict, words in samples)
            (root / "ANALIZA-DZIEN-1.md").write_text(
                "# Dzień 1 (2026-12-25)\n| Tekst | Słowa | Werdykt | x |\n|---|---:|---|---|\n" + rows,
                encoding="utf-8")
            trend = length_verdict_trend(root)
            self.assertEqual(len(trend), 1)
            self.assertAlmostEqual(trend[0]["spearman_length_verdict"], 1.0)
            self.assertEqual(trend[0]["mean_words_by_verdict"], {
                "Human Written": 2.0, "Mostly Human": 4.0, "AI Generated": 8.0})

    def test_length_verdict_trend_is_none_when_values_cannot_correlate(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "teksty").mkdir()
            for identifier in ("001", "002"):
                (root / "teksty" / f"{identifier}-probka.md").write_text(
                    "# Tekst\n## Tekst do testu\nDwa słowa.\n", encoding="utf-8")
            (root / "ANALIZA-DZIEN-1.md").write_text(
                "# Dzień 1 (2026-12-25)\n| Tekst | Słowa | Werdykt | x |\n|---|---:|---|---|\n"
                "| 001 próbka | 2 | Human Written | x |\n| 002 próbka | 2 | AI Generated | x |\n", encoding="utf-8")
            self.assertIsNone(length_verdict_trend(root)[0]["spearman_length_verdict"])


if __name__ == "__main__":
    unittest.main()
