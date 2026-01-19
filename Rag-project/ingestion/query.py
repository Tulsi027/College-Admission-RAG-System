import os
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
import google.generativeai as genai
from rag_prompt import build_rag_prompt
import pickle

# Load API key
genai.configure(api_key=os.environ["GEMINI_API_KEY"])

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Load FAISS index
index = faiss.read_index("data/faiss.index")

# Load chunks
with open("data/chunks.pkl", "rb") as f:
    chunks = pickle.load(f)

# Gemini model
llm = genai.GenerativeModel("gemini-2.5-flash")

def search_and_answer(query, top_k=2):
    query_embedding = model.encode([query]).astype("float32")
    distances, indices = index.search(query_embedding, top_k)

    retrieved_chunks = [chunks[i]["text"] for i in indices[0]]

    prompt = build_rag_prompt(retrieved_chunks, query)

    response = llm.generate_content(prompt)
    return response.text

# Test query
question = "What fees do OBC students need to pay?"
answer = search_and_answer(question)

print("\nQUESTION:")
print(question)
print("\nANSWER:")
print(answer)
