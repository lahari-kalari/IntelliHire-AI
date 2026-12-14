
import fitz


def extract_text_from_pdf(pdf_file):
    """
    Extract readable text from an uploaded PDF resume.
    """

    try:
        pdf_bytes = pdf_file.read()

        document = fitz.open(
            stream=pdf_bytes,
            filetype="pdf"
        )

        extracted_text = ""

        for page in document:
            extracted_text += page.get_text("text") + "\n"

        document.close()

        if not extracted_text.strip():
            return None, "No readable text found in this PDF."

        return extracted_text.strip(), None

    except Exception as error:
        return None, f"PDF extraction failed: {error}"
