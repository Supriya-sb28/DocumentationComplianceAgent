from pypdf import PdfReader
import os


def extract_pdf_text(pdf_path):
    """
    Extracts text from a PDF file.
    """
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    reader = PdfReader(pdf_path)

    text = ""

    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"

    return text


if __name__ == "__main__":
    pdf_path = "data/guidelines.pdf"

    extracted_text = extract_pdf_text(pdf_path)

    print("PDF loaded successfully!")
    print("-" * 50)
    print(extracted_text[:1000])   # Prints first 1000 characters