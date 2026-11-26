import unittest

from app.services.skill_extractor import extract_skills


class TestSkillExtractor(unittest.TestCase):

    def test_basic_skills(self):
        text = "I know Python, SQL and Flask."
        result = extract_skills(text)

        self.assertEqual(result, ["Python", "Flask", "SQL"])

    def test_case_insensitive(self):
        text = "PYTHON and MYSQL"
        result = extract_skills(text)

        self.assertEqual(result, ["Python", "MySQL"])

    def test_skill_not_part_of_another_word(self):
        text = "I use JavaScript for web development."
        result = extract_skills(text)

        self.assertIn("JavaScript", result)
        self.assertNotIn("Java", result)

    def test_multiple_skills(self):
        text = "Machine Learning, NLP, Pandas and Power BI"
        result = extract_skills(text)

        self.assertEqual(
            result,
            [
                "Pandas",
                "Machine Learning",
                "Natural Language Processing",
                "Power BI"
            ]
        )

    def test_empty_text(self):
        result = extract_skills("")
        self.assertEqual(result, [])

    def test_no_skills(self):
        result = extract_skills("I enjoy reading books.")
        self.assertEqual(result, [])


if __name__ == "__main__":
    unittest.main()
    