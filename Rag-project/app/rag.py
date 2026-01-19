import faiss
import json
import numpy as np
from sentence_transformers import SentenceTransformer
import google.generativeai as genai
import os
import pickle

# Load Gemini
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model_llm = genai.GenerativeModel("gemini-2.5-flash")

# Load embedding model (CPU)
embed_model = SentenceTransformer("all-MiniLM-L6-v2")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")

# Load chunks
with open(os.path.join(DATA_DIR, "chunks.pkl"), "rb") as f:
    chunks = pickle.load(f)


# Load data
index = faiss.read_index(os.path.join(DATA_DIR, "faiss.index"))
embeddings = np.load(os.path.join(DATA_DIR, "embeddings.npy"))



def rag_answer(query, top_k=3):
    query_embedding = embed_model.encode([query])
    distances, indices = index.search(np.array(query_embedding), top_k)

    context = ""
    for idx in indices[0]:
        context += chunks[idx]["text"] + "\n\n"

    prompt = f"""
    Answer the question using only the context below.

    Context:
    {context}

    Question:
    {query}
    """

    response = model_llm.generate_content(prompt)
    return response.text
