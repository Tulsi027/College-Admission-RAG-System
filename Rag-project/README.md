# 🎓 College Admission RAG System

A production-ready **Retrieval-Augmented Generation (RAG)** system designed to provide intelligent answers about college admission processes. This project leverages advanced AI technologies to extract information from PDF documents and deliver accurate, context-aware responses through a user-friendly web interface.

## 📋 Table of Contents
- [Overview](#overview)
- [Why This Project?](#why-this-project)
- [Key Features](#key-features)
- [Tech Stack](#tech-stack)
- [Architecture](#architecture)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Usage](#usage)
- [How It Works](#how-it-works)
- [API Documentation](#api-documentation)
- [Future Enhancements](#future-enhancements)
- [Contributing](#contributing)
- [License](#license)

## 🔍 Overview

The **College Admission RAG System** is an AI-powered question-answering application that helps students and administrators get instant, accurate answers about college admission procedures. By combining document retrieval with generative AI, it ensures responses are grounded in actual admission policies rather than hallucinated information.

## 💡 Why This Project?

Traditional chatbots often provide generic or inaccurate information. This project solves that problem by:

- **Grounding AI responses in real documents**: All answers are based on official admission PDFs
- **Reducing information overload**: Students can ask natural language questions instead of reading lengthy documents
- **Ensuring accuracy**: Uses RAG architecture to retrieve relevant context before generating answers
- **Scalability**: Can be easily adapted for any document-based Q&A system (HR policies, technical documentation, legal documents, etc.)

## ✨ Key Features

- 📄 **PDF Document Processing**: Automatically extracts and processes text from PDF files
- 🔍 **Semantic Search**: Uses vector embeddings for intelligent document retrieval
- 🤖 **AI-Powered Responses**: Leverages Google Gemini 2.5 Flash for natural language generation
- ⚡ **Fast Retrieval**: FAISS-based vector database for millisecond-level search
- 🌐 **REST API**: FastAPI backend with CORS support for easy integration
- 💻 **Web Interface**: Clean, responsive frontend for user interaction
- 🎯 **Context-Aware**: Retrieves top-K relevant chunks before answering
- 🔒 **Secure**: API keys stored as environment variables, never in code

## 🛠️ Tech Stack

### Backend
- **[FastAPI](https://fastapi.tiangolo.com/)** - Modern, high-performance web framework
- **[Python 3.8+](https://www.python.org/)** - Core programming language
- **[Google Gemini 2.5 Flash](https://ai.google.dev/)** - LLM for text generation

### AI & Machine Learning
- **[Sentence Transformers](https://www.sbert.net/)** - Text embedding model (`all-MiniLM-L6-v2`)
- **[FAISS](https://github.com/facebookresearch/faiss)** - Facebook AI Similarity Search for vector indexing
- **[NumPy](https://numpy.org/)** - Numerical computing for embeddings

### Document Processing
- **[PyPDF](https://pypdf.readthedocs.io/)** - PDF text extraction
- **Custom Chunking Algorithm** - Intelligent text segmentation

### Frontend
- **HTML5/CSS3** - Clean, modern UI
- **Vanilla JavaScript** - Lightweight, no framework dependencies
- **Fetch API** - Asynchronous communication with backend

## 🏗️ Architecture

```
┌─────────────────┐
│   PDF Document  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Load & Extract │  (pypdf)
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Chunk Text     │  (400 words/chunk)
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Generate       │  (Sentence Transformers)
│  Embeddings     │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Store in       │  (FAISS Index)
│  Vector DB      │
└────────┬────────┘
         │
         ▼
┌─────────────────────────────────────┐
│          RAG Pipeline               │
│                                     │
│  User Query → Embed Query           │
│            ↓                        │
│  Retrieve Top-K Chunks (FAISS)      │
│            ↓                        │
│  Build Context + Prompt             │
│            ↓                        │
│  Generate Answer (Gemini)           │
└─────────────────────────────────────┘
```

## 📁 Project Structure

```
Rag-project/
├── app/
│   ├── main.py              # FastAPI application & endpoints
│   └── rag.py               # RAG logic (retrieval + generation)
│
├── ingestion/
│   ├── load_pdf.py          # PDF text extraction
│   ├── chunk_text.py        # Text chunking algorithm
│   ├── embed.py             # Generate & store embeddings
│   ├── faiss_store.py       # FAISS index management
│   ├── query.py             # Query testing utilities
│   └── rag_prompt.py        # Prompt engineering
│
├── data/
│   ├── embeddings.npy       # Stored text embeddings
│   ├── faiss.index          # FAISS vector database
│   └── chunks.pkl           # Serialized text chunks
│
├── frontend/
│   └── index.html           # Web interface
│
└── README.md                # Project documentation
```

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Google Gemini API key

### Step 1: Clone the Repository
```bash
git clone https://github.com/yourusername/rag-project.git
cd rag-project
```

### Step 2: Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### Step 3: Install Dependencies
```bash
pip install fastapi uvicorn sentence-transformers faiss-cpu pypdf google-generativeai numpy pydantic
```

### Step 4: Prepare Your Data
1. Place your PDF document in the `data/` folder (e.g., `admission_process.pdf`)
2. Run the ingestion pipeline:
```bash
cd ingestion
python embed.py
```

This will:
- Extract text from the PDF
- Create text chunks
- Generate embeddings
- Store them in FAISS index

## 💻 Usage

### Start the Backend Server
```bash
cd app
uvicorn main:app --reload --port 8000
```

The API will be available at `http://localhost:8000`

### Open the Frontend
Simply open `frontend/index.html` in your web browser, or serve it using:
```bash
cd frontend
python -m http.server 8080
```

Then navigate to `http://localhost:8080`

### Using the Application
1. Type your question in the text area (e.g., "What documents are required for admission?")
2. Click the "Ask" button
3. Get an AI-generated answer based on the document content

## 🔄 How It Works

### 1. **Document Ingestion**
- PDFs are loaded using PyPDF
- Text is extracted page by page
- Content is split into manageable chunks (~400 words each)

### 2. **Embedding Generation**
- Each chunk is converted to a 384-dimensional vector using `all-MiniLM-L6-v2`
- Embeddings capture semantic meaning of the text
- Stored as NumPy arrays and indexed with FAISS

### 3. **Query Processing**
- User question is embedded using the same model
- FAISS performs similarity search to find top-K relevant chunks
- Retrieved chunks form the context for the LLM

### 4. **Answer Generation**
- Context + Question are combined into a prompt
- Google Gemini 2.5 Flash generates a contextual answer
- Response is returned to the user via REST API

## 📡 API Documentation

### POST `/ask`
Ask a question and get an AI-generated answer.

**Request Body:**
```json
{
  "question": "What is the admission deadline?"
}
```

**Response:**
```json
{
  "question": "What is the admission deadline?",
  "answer": "Based on the admission document, the deadline for regular admission is March 31st, 2024."
}
```

**cURL Example:**
```bash
curl -X POST http://localhost:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "What documents do I need?"}'
```

## 🔮 Future Enhancements

- [ ] **Multi-document support**: Index multiple PDFs simultaneously
- [ ] **User authentication**: Secure access with JWT tokens
- [ ] **Chat history**: Store conversation context for follow-up questions
- [ ] **Advanced chunking**: Implement semantic chunking based on document structure
- [ ] **Multilingual support**: Add support for non-English documents
- [ ] **Hybrid search**: Combine keyword search with semantic search
- [ ] **Admin dashboard**: UI for managing documents and monitoring usage


## 📄 License

This project is open source and available under the [MIT License](LICENSE).


---

⭐ **If you find this project helpful, please give it a star!** ⭐
