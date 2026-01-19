from pypdf import PdfReader

def load_pdf_text(pdf_path):
    reader = PdfReader(pdf_path)
    pages = []

    for i, page in enumerate(reader.pages):
        text = page.extract_text()
        if text:
            pages.append(f"--- Page {i+1} ---\n{text}")

    return pages


def chunk_text(pages, max_words=400):
    chunks = []
    current_chunk = ""
    current_word_count = 0
    chunk_id = 1

    for page_text in pages:
        words = page_text.split()
        word_count = len(words)

        if current_word_count + word_count > max_words:
            chunks.append({
                "id": chunk_id,
                "text": current_chunk.strip()
            })
            chunk_id += 1
            current_chunk = page_text
            current_word_count = word_count
        else:
            current_chunk += "\n" + page_text
            current_word_count += word_count

    if current_chunk.strip():
        chunks.append({
            "id": chunk_id,
            "text": current_chunk.strip()
        })

    return chunks
