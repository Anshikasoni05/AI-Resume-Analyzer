import unittest

from app.services.text_preprocessor import preprocess_text


class TestTextPreprocessor(unittest.TestCase):

    def test_lowercase(self):
        result = preprocess_text("PYTHON SQL")
        self.assertEqual(result, "python sql")

    def test_extra_spaces(self):
        result = preprocess_text("Python     SQL")
        self.assertEqual(result, "python sql")

    def test_special_characters(self):
        result = preprocess_text("Python!!! SQL@@@")
        self.assertEqual(result, "python sql")

    def test_technical_skills(self):
        result = preprocess_text("C++ C# .NET")
        self.assertEqual(result, "c++ c# .net")

    def test_empty_text(self):
        result = preprocess_text("")
        self.assertEqual(result, "")


if __name__ == "__main__":
    unittest.main()