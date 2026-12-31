#!/usr/bin/env python3
"""Walidacja struktury i deklarowanej liczby słów plików teksty/*.md."""

from __future__ import annotations

import re
import sys
from pathlib import Path


SECTION_HEADING = "## Tekst do testu"
NUMBER_RE = re.compile(r"^(\d+)(?:-|\.)")
DECLARED_RE = re.compile(r"(?<!\d)(\d+)\s+s(?:łowa|łowo|łów|lowa|lowo|low)\b", re.IGNORECASE)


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


def main() -> int:
    root = Path(__file__).resolve().parent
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
