from fastapi import FastAPI
from pydantic import BaseModel
from app.rag import rag_answer
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.rag import rag_answer

app = FastAPI(title="College Admission RAG System")

class Query(BaseModel):
    question: str


@app.post("/ask")
def ask_question(q: Query):
    answer = rag_answer(q.question)
    return {
        "question": q.question,
        "answer": answer
    }

app = FastAPI()

# ✅ CORS FIX
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # allow all origins (ok for local dev)
    allow_credentials=True,
    allow_methods=["*"],   # allow OPTIONS, POST, GET
    allow_headers=["*"],
)

@app.post("/ask")
def ask_question(payload: dict):
    question = payload.get("question")
    answer = rag_answer(question)
    return {
        "question": question,
        "answer": answer
    }
