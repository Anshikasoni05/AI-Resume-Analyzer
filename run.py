from app.services.skill_extractor import extract_skills
from flask import Flask, render_template, request
from app.services.resume_parser import extract_resume_text

app = Flask(
    __name__,
    template_folder="app/templates",
    static_folder="app/static"
)

app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024

ALLOWED_EXTENSIONS = {"pdf", "docx"}


def allowed_file(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )


@app.route("/", methods=["GET", "POST"])
def home():
    detected_skills = []
    extracted_text = None
    error = None

    if request.method == "POST":

        if "resume" not in request.files:
            error = "Please select a resume."

        else:
            file = request.files["resume"]

            if file.filename == "":
                error = "No file selected."

            elif not allowed_file(file.filename):
                error = "Only PDF and DOCX files are allowed."

            else:
                try:
                    file_bytes = file.read()

                    if not file_bytes:
                        error = "The selected file is empty."

                    else:
                        extension = file.filename.rsplit(".", 1)[1].lower()

                        extracted_text = extract_resume_text(
                            file_bytes,
                            extension
                        )

                        if not extracted_text:
                            error = (
                                "No readable text found. "
                                "The PDF may be scanned or image-based."
                            )
                        else:
                            detected_skills = extract_skills(extracted_text)

                except Exception:
                    error = (
                        "Unable to process this document. "
                        "Please upload a valid PDF or DOCX file."
                    )

    return render_template(
        "index.html",
        extracted_text=extracted_text,
        detected_skills=detected_skills,
        error=error
    )


if __name__ == "__main__":
    app.run(debug=True)