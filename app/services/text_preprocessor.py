import re


def preprocess_text(text):
    """
    Clean and normalize extracted resume text.
    """

    if not isinstance(text, str):
        raise TypeError("Input must be a string.")

    # Convert text to lowercase
    text = text.lower()

    # Remove unwanted characters while preserving
    # useful symbols in technical skills
    text = re.sub(r"[^a-z0-9\s+#./-]", " ", text)

    # Replace multiple spaces and line breaks
    # with a single space
    text = re.sub(r"\s+", " ", text)

    # Remove spaces from beginning and end
    text = text.strip()

    return text