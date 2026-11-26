import re


# Skill dictionary with standard names and alternative spellings
SKILL_DICTIONARY = {
    "Python": ["python"],
    "Java": ["java"],
    "JavaScript": ["javascript", "js"],
    "C++": ["c++"],
    "C#": ["c#"],
    "HTML": ["html"],
    "CSS": ["css"],
    "React": ["react", "react.js"],
    "Flask": ["flask"],
    "Django": ["django"],
    "SQL": ["sql"],
    "MySQL": ["mysql"],
    "PostgreSQL": ["postgresql"],
    "MongoDB": ["mongodb"],
    "Pandas": ["pandas"],
    "NumPy": ["numpy"],
    "Scikit-learn": ["scikit-learn", "sklearn"],
    "TensorFlow": ["tensorflow"],
    "PyTorch": ["pytorch"],
    "Machine Learning": ["machine learning", "ml"],
    "Deep Learning": ["deep learning"],
    "Natural Language Processing": ["natural language processing", "nlp"],
    "Data Analysis": ["data analysis"],
    "Data Visualization": ["data visualization"],
    "Power BI": ["power bi"],
    "Tableau": ["tableau"],
    "Microsoft Excel": ["microsoft excel", "excel"],
    "Git": ["git"],
    "GitHub": ["github"],
    "REST API": ["rest api", "restful api"]
}


def extract_skills(text):
    """
    Identify skills present in the supplied resume text.
    Returns a list of standardized skill names.
    """

    if not isinstance(text, str):
        raise TypeError("Input must be a string.")

    detected_skills = []

    for skill, aliases in SKILL_DICTIONARY.items():

        for alias in aliases:

            pattern = r"(?<!\w)" + re.escape(alias) + r"(?!\w)"

            if re.search(pattern, text, re.IGNORECASE):
                detected_skills.append(skill)
                break

    return detected_skills