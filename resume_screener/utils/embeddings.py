"""Semantic embedding and similarity using Sentence Transformers + FAISS."""

import numpy as np
import streamlit as st

# Lazy-loaded globals
_model = None


@st.cache_resource(show_spinner="Loading embedding model...")
def load_model():
    """Load the sentence transformer model (cached across sessions)."""
    from sentence_transformers import SentenceTransformer
    return SentenceTransformer("all-MiniLM-L6-v2")


def get_model():
    """Get or initialize the embedding model."""
    global _model
    if _model is None:
        _model = load_model()
    return _model


@st.cache_data(show_spinner=False)
def get_embedding(_text: str) -> np.ndarray:
    """Generate embedding for a text string."""
    model = get_model()
    return model.encode(_text, normalize_embeddings=True)


def compute_similarity(text_a: str, text_b: str) -> float:
    """Compute cosine similarity between two texts.

    Returns a score between 0 and 100.
    """
    emb_a = get_embedding(text_a)
    emb_b = get_embedding(text_b)
    similarity = float(np.dot(emb_a, emb_b))
    return round(max(0, min(100, similarity * 100)), 1)


def rank_resumes_against_jd(resume_texts: list, jd_text: str) -> list:
    """Rank multiple resumes against a JD using FAISS.

    Returns list of (index, similarity_score) sorted by score descending.
    """
    import faiss

    model = get_model()
    jd_emb = model.encode([jd_text], normalize_embeddings=True).astype("float32")
    resume_embs = model.encode(resume_texts, normalize_embeddings=True).astype("float32")

    # Build FAISS index
    dimension = resume_embs.shape[1]
    index = faiss.IndexFlatIP(dimension)  # Inner product = cosine for normalized vectors
    index.add(resume_embs)

    # Search for top-k matches
    k = len(resume_texts)
    scores, indices = index.search(jd_emb, k)

    results = []
    for i in range(k):
        idx = int(indices[0][i])
        score = round(float(scores[0][i]) * 100, 1)
        results.append((idx, max(0, min(100, score))))

    return results
