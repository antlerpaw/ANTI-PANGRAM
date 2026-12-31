import unittest
from pathlib import Path

from waliduj import count_words, declared_counts, extract_test_text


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


if __name__ == "__main__":
    unittest.main()
