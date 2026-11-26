import fitz
from docx import Document
from io import BytesIO


def extract_text_from_pdf(file_bytes):
    """Extract text from a PDF resume."""

    text = ""

    pdf = fitz.open(stream=file_bytes, filetype="pdf")

    for page in pdf:
        text += page.get_text() + "\n"

    pdf.close()

    return text.strip()


def extract_text_from_docx(file_bytes):
    """Extract text from a DOCX resume."""

    document = Document(BytesIO(file_bytes))

    text = []

    for paragraph in document.paragraphs:
        if paragraph.text.strip():
            text.append(paragraph.text)

    return "\n".join(text)


def extract_resume_text(file_bytes, extension):

    if extension == "pdf":
        return extract_text_from_pdf(file_bytes)

    elif extension == "docx":
        return extract_text_from_docx(file_bytes)

    else:
        raise ValueError("Unsupported file format")