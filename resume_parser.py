import io
from pypdf import PdfReader


def extract_resume_text(uploaded_file) -> str:
    """Extracts text from an uploaded Streamlit PDF file buffer.

    Args:
        uploaded_file: The Streamlit UploadedFile object.

    Returns:
        str: Extracted raw text content.
    """
    try:
        # Read the file bytes directly from memory
        pdf_bytes = io.BytesIO(uploaded_file.getvalue())
        reader = PdfReader(pdf_bytes)

        text = ""
        for page in reader.pages:
            extracted = page.extract_text()
            if extracted:
                text += extracted + "\n"

        text = text.strip()

        if not text:
            raise ValueError(
                "Could not extract any readable text. The PDF might be scanned or image-based."
            )

        return text

    except Exception as e:
        raise RuntimeError(f"Error reading PDF file: {str(e)}") from e