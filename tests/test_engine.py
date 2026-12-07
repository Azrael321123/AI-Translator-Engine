
import unittest
from unittest.mock import patch

import engine


class FakeTokenizer:
    def encode(self, text, add_special_tokens=False):
        return [1, 2, 3]

    def decode(self, tokens, skip_special_tokens=True):
        return "Hello"


class TestTranslationEngine(unittest.TestCase):

    def test_english_code(self):
        self.assertEqual(
            engine.normalize_language("en"),
            "eng_Latn"
        )

    def test_georgian_code(self):
        self.assertEqual(
            engine.normalize_language("ka"),
            "kat_Geor"
        )

    def test_russian_code(self):
        self.assertEqual(
            engine.normalize_language("ru"),
            "rus_Cyrl"
        )

    def test_unsupported_language(self):
        with self.assertRaises(ValueError):
            engine.normalize_language("unknown_language")

    def test_empty_text(self):
        self.assertEqual(
            engine.translate_text("", "en", "ka"),
            ""
        )

    def test_same_language(self):
        with patch("engine.load_model") as mocked_load:
            result = engine.translate_text(
                "Hello",
                "en",
                "en"
            )

            self.assertEqual(result, "Hello")
            mocked_load.assert_not_called()

    def test_translation(self):
        fake_tokenizer = FakeTokenizer()

        with patch("engine.load_model"):
            with patch.object(
                engine,
                "tokenizer",
                fake_tokenizer
            ):
                with patch(
                    "engine.translate_chunk",
                    return_value="გამარჯობა"
                ):
                    result = engine.translate_text(
                        "Hello",
                        "en",
                        "ka"
                    )

        self.assertEqual(result, "გამარჯობა")


if __name__ == "__main__":
    unittest.main()
