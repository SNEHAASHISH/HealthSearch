from typing import List, Tuple
import numpy as np
from dataclasses import dataclass

@dataclass
class StoredNote:
    patient_id: str
    note: str
    embedding: np.ndarray

class InMemoryStore:
    """
    Minimal, thread-safe-ish store. For interview task scope this is adequate.
    """
    def __init__(self):
        self._notes: List[StoredNote] = []

    def add(self, patient_id: str, note: str, embedding: np.ndarray) -> None:
        self._notes.append(StoredNote(patient_id, note, embedding))

    def search(self, query_vec: np.ndarray, top_k: int = 3) -> List[Tuple[StoredNote, float]]:
        if not self._notes:
            return []
        # Stack to (N, D)
        mat = np.stack([n.embedding for n in self._notes], axis=0)  # shape (N, D)
        # Cosine sim given embeddings are already unit-normalized
        sims = mat @ query_vec  # (N,)
        idx = np.argpartition(-sims, kth=min(top_k, sims.size)-1)[:top_k]
        # Sort top_k by score desc
        idx = idx[np.argsort(-sims[idx])]
        return [(self._notes[i], float(sims[i])) for i in idx]

store = InMemoryStore()
