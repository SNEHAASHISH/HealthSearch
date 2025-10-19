from fastapi import FastAPI, Depends, HTTPException, status, Query
from fastapi.middleware.cors import CORSMiddleware
from .config import settings
from .auth import require_api_key
from .schemas import NoteIn, SearchResponse, NoteOut
from .embeddings import embed_text
from .storage import store

app = FastAPI(title=settings.API_NAME, version=settings.API_VERSION)

# CORS (adjust for your needs)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], allow_methods=["*"], allow_headers=["*"]
)

@app.get("/health", tags=["meta"])
async def health():
    return {"status": "ok", "service": settings.API_NAME, "version": settings.API_VERSION}

@app.post("/add_note", tags=["notes"], dependencies=[Depends(require_api_key)], status_code=status.HTTP_201_CREATED)
async def add_note(payload: NoteIn):
    # Basic guards
    if len(payload.note) > settings.MAX_NOTE_LEN:
        raise HTTPException(status_code=413, detail=f"Note exceeds {settings.MAX_NOTE_LEN} characters")

    vec = embed_text(payload.note)
    # Store
    from .storage import store
    store.add(payload.patient_id, payload.note, vec)

    return {"message": "note_ingested", "patient_id": payload.patient_id, "vector_dim": len(vec)}

@app.get("/search_notes", response_model=SearchResponse, tags=["search"], dependencies=[Depends(require_api_key)])
async def search_notes(q: str = Query(..., min_length=1, description="Free-text clinical query"),
                       k: int = Query(settings.TOP_K, ge=1, le=25, description="Top-K results")):
    q_vec = embed_text(q)
    results = store.search(q_vec, top_k=k)
    return SearchResponse(
        query=q,
        results=[NoteOut(patient_id=n.patient_id, note=n.note, similarity=score) for (n, score) in results]
    )
