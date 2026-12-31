import unittest
import tempfile
from pathlib import Path

from waliduj import count_words, corpus_statistics, declared_counts, extract_test_text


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


class StatisticsTests(unittest.TestCase):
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
        self.assertEqual(len(reports), 7)
        final_day = reports[-1]
        self.assertEqual(final_day["date"], "2026-12-31")
        self.assertEqual(final_day["count"], 9)
        self.assertEqual(final_day["longest_human"]["path"], "068 środek segmentu AI")
        self.assertEqual(final_day["longest_human"]["words"], 192)


if __name__ == "__main__":
    unittest.main()
