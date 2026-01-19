from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
from chunk_text import load_pdf_text, chunk_text
import pickle

# Load model (CPU safe)
model = SentenceTransformer("all-MiniLM-L6-v2")

# Load and chunk PDF
pages = load_pdf_text("data/admission_process.pdf")
chunks = chunk_text(pages)

texts = [chunk["text"] for chunk in chunks]

# Generate embeddings
embeddings = model.encode(texts, show_progress_bar=True)
embeddings = np.array(embeddings).astype("float32")

# Save embeddings
np.save("data/embeddings.npy", embeddings)

# Create FAISS index
dimension = embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(embeddings)

# Save FAISS index
faiss.write_index(index, "data/faiss.index")

print("✅ Ingestion complete")
print(f"Total chunks indexed: {len(chunks)}")

with open("data/chunks.pkl", "wb") as f:
    pickle.dump(chunks, f)
