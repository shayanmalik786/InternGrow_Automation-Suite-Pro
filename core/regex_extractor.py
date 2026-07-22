import re

from core.logger import ActivityLogger


class RegexExtractor:
    """Extracts useful information from text files."""

    PATTERNS = {
        "Emails": r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
        "Phone Numbers": r"(?:\+92|0)?3[0-9]{2}[- ]?[0-9]{7}",
        "URLs": r"https?://[^\s]+",
        "Numbers": r"\b\d+(?:\.\d+)?\b",
        "Dates": r"\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b",
        "CNIC": r"\b\d{5}-\d{7}-\d\b"
    }

    logger = ActivityLogger()

    @staticmethod
    def read_file(file_path):

        with open(
            file_path,
            "r",
            encoding="utf-8",
            errors="ignore"
        ) as file:
        

            return file.read()

    @classmethod
    def extract(cls, file_path):

        text = cls.read_file(file_path)

        results = {}

        total_matches = 0

        for name, pattern in cls.PATTERNS.items():

            matches = sorted(
                set(
                    re.findall(
                        pattern,
                        text
                    )
                )
            )

            results[name] = matches

            total_matches += len(matches)

        cls.logger.log(
            "Regex Extraction",
            (
                f"File: {file_path}\n"
                f"Patterns Checked: {len(cls.PATTERNS)}\n"
                f"Total Matches: {total_matches}"
            )
        )

        return results

    @classmethod
    def custom_pattern(
        cls,
        file_path,
        pattern
    ):

        text = cls.read_file(file_path)

        matches = sorted(
            set(
                re.findall(
                    pattern,
                    text
                )
            )
        )

        cls.logger.log(
            "Custom Regex",
            (
                f"File: {file_path}\n"
                f"Pattern: {pattern}\n"
                f"Matches Found: {len(matches)}"
            )
        )

        return matches