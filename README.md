# HealthSearch API

HealthSearch is a FastAPI-based microservice that performs semantic search over clinical notes. 
It lets you add patient notes, generate vector embeddings, and find similar notes by meaning rather than exact keywords.

---

## Features
- Built with FastAPI (Python 3.9)
- Semantic search using cosine similarity
- Embedding backend selectable: mock or Sentence-Transformers
- Lightweight in-memory data store (no database setup needed)
- Header-based API key authentication
- Fully containerized with Docker
- Unit-tested with pytest

---

## Tech Stack
- Language: Python 3.9
- Framework: FastAPI
- Server: Uvicorn
- Embeddings: Sentence-Transformers / Mock vectors
- Storage: In-memory (RAM)
- Testing: Pytest
- Containerization: Docker

---

## API Key Setup
All endpoints require a header-based API key.

Default key:
super-secret-demo-key

To override:
export HEALTHSEARCH_API_KEY=mycustomkey

Add this header in every request:
X-API-Key: mycustomkey

---

## Embedding Backend Options
Two modes are available:

1. mock – Generates deterministic random vectors (fast, no downloads).
   export EMBEDDING_BACKEND=mock

2. model – Uses Sentence-Transformers (all-MiniLM-L6-v2) for real embeddings.
   export EMBEDDING_BACKEND=model

---

## Local Setup

1. Download the repository

2. Create a virtual environment
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\\Scripts\\activate

3. Install dependencies
   pip install --upgrade pip setuptools wheel
   pip install -r requirements.txt

4. Run the API
   uvicorn app.main:app --reload

Then open your browser at:
http://127.0.0.1:8000/docs

---

## API Documentation

### POST /add_note
Adds a clinical note and stores its embedding.

Request Example:
{
  "patient_id": "P001",
  "note": "Patient reports chest pain and shortness of breath."
}

Headers:
X-API-Key: super-secret-demo-key

Response Example:
{
  "message": "note_ingested",
  "patient_id": "P001",
  "vector_dim": 384
}

### GET /search_notes
Searches for similar clinical notes based on meaning.

Query Example:
q=shortness of breath

Response Example:
{
  "query": "shortness of breath",
  "results": [
    {
      "patient_id": "P001",
      "note": "Patient reports chest pain and shortness of breath.",
      "similarity": 0.83
    }
  ]
}

---

## Running Tests
pytest -q

Expected output:
. [100%]
1 passed in 0.42s

---

## Running via Docker (Python 3.9)

Build the image:
docker build -t healthsearch:py39 .

Run the container:
docker run -p 8000:8000 -e HEALTHSEARCH_API_KEY=super-secret-demo-key -e EMBEDDING_BACKEND=mock healthsearch:py39

Access the API docs at:
http://127.0.0.1:8000/docs

---

## How It Works
1. /add_note → takes note text → generates embedding → stores {patient_id, note, embedding} in memory.
2. /search_notes → embeds query → computes cosine similarity against all stored vectors → returns top 3 matches.

---

## Current Storage Model
- Uses in-memory list (InMemoryStore) defined in storage.py
- No external database required
- Data is lost when the server restarts
- Perfect for demos or HR submissions

---

## Future Improvements
- Persistent DB (SQLite or PostgreSQL + pgvector)
- Pagination for larger datasets
- Batch ingestion of notes
- Hybrid keyword + embedding search
- Simple web dashboard for doctors

---

## Example Workflow

Add note:
curl -X POST http://127.0.0.1:8000/add_note -H "X-API-Key: super-secret-demo-key" -H "Content-Type: application/json" -d '{"patient_id":"P001","note":"Patient reports chest pain and shortness of breath."}'

Search:
curl -G http://127.0.0.1:8000/search_notes -H "X-API-Key: super-secret-demo-key" --data-urlencode "q=dyspnea"

Response:
{
  "query": "dyspnea",
  "results": [
    {
      "patient_id": "P001",
      "note": "Patient reports chest pain and shortness of breath.",
      "similarity": 0.82
    }
  ]
}

---

## Author
Developer: [Your Name]
Email: [your.email@example.com]
Role: SDE Candidate — Checkmed HR Challenge
Tech Stack: Python · FastAPI · Docker · ML Embeddings