import unittest

from smart_text_analyzer import analyze_input, analyze_text


class AnalyzeTextTests(unittest.TestCase):
    def test_counts_words_characters_and_most_frequent_word(self):
        result = analyze_text("Python is powerful. Python is versatile.")

        self.assertEqual(result, {
            "word_count": 6,
            "character_count": 40,
            "most_frequent_word": "python",
        })

    def test_empty_input(self):
        self.assertEqual(analyze_text(""), {
            "word_count": 0,
            "character_count": 0,
            "most_frequent_word": None,
        })

    def test_whitespace_only_input(self):
        self.assertEqual(analyze_text("  \n"), {
            "word_count": 0,
            "character_count": 3,
            "most_frequent_word": None,
        })

    def test_tie_uses_first_occurring_word(self):
        self.assertEqual(
            analyze_text("apple banana")["most_frequent_word"],
            "apple",
        )

    def test_invalid_input_returns_json_error(self):
        self.assertEqual(
            analyze_input(None),
            {"error": "Input must be a string."},
        )


if __name__ == "__main__":
    unittest.main()