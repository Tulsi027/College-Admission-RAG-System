from pypdf import PdfReader

def load_pdf_text(pdf_path):
    reader = PdfReader(pdf_path)
    text = ""

    for i, page in enumerate(reader.pages):
        page_text = page.extract_text()
        if page_text:
            text += f"\n--- Page {i+1} ---\n"
            text += page_text

    return text

if __name__ == "__main__":
    pdf_path = "data/admission_process.pdf"
    extracted_text = load_pdf_text(pdf_path)

    print(extracted_text)
