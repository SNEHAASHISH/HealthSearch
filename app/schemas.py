from pydantic import BaseModel, Field, constr

class NoteIn(BaseModel):
    patient_id: constr(strip_whitespace=True, min_length=1, max_length=128) = Field(..., example="P001")
    note: constr(strip_whitespace=True, min_length=1) = Field(..., example="Patient reports chest pain and shortness of breath.")

class NoteOut(BaseModel):
    patient_id: str
    note: str
    similarity: float

class SearchResponse(BaseModel):
    query: str
    results: list[NoteOut]
