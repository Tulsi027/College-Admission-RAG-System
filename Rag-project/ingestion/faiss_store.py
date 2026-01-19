import faiss
import numpy as np

# Load embeddings
embeddings = np.load("data/embeddings.npy")

dimension = embeddings.shape[1]

index = faiss.IndexFlatL2(dimension)
index.add(embeddings)

print("Total vectors stored:", index.ntotal)
