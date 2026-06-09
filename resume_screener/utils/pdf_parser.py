"""PDF text extraction utilities."""

import pdfplumber
import io
import re
from typing import Optional


def extract_text_from_pdf(file) -> Optional[str]:
    """Extract text from an uploaded PDF file.

    Args:
        file: Streamlit UploadedFile object or file path string.

    Returns:
        Extracted text or None if extraction fails.
    """
    try:
        if isinstance(file, str):
            pdf = pdfplumber.open(file)
        else:
            pdf = pdfplumber.open(io.BytesIO(file.read()))
            file.seek(0)  # Reset for potential re-reads

        pages_text = []
        for page in pdf.pages:
            text = page.extract_text()
            if text:
                pages_text.append(text)
        pdf.close()

        full_text = "\n".join(pages_text)
        return clean_text(full_text) if full_text.strip() else None

    except Exception as e:
        print(f"PDF extraction error: {e}")
        return None


def clean_text(text: str) -> str:
    """Clean and normalize extracted text."""
    # Collapse multiple whitespace
    text = re.sub(r'\s+', ' ', text)
    # Remove special characters but keep punctuation
    text = re.sub(r'[^\w\s.,;:!?@#$%&*()\-/\'\"]+', '', text)
    return text.strip()


def extract_candidate_name(text: str) -> str:
    """Attempt to extract candidate name from resume text.

    Heuristic: the first line or first capitalized words are usually the name.
    """
    lines = text.strip().split('\n')
    if not lines:
        return "Unknown Candidate"

    first_line = lines[0].strip()
    # Remove common headers
    skip_words = {'resume', 'curriculum', 'vitae', 'cv', 'profile'}
    if first_line.lower() in skip_words:
        first_line = lines[1].strip() if len(lines) > 1 else "Unknown Candidate"

    # Take first few words that look like a name (capitalized, no digits)
    words = first_line.split()
    name_parts = []
    for w in words[:4]:
        cleaned = re.sub(r'[^a-zA-Z.\-]', '', w)
        if cleaned and cleaned[0].isupper():
            name_parts.append(cleaned)
        else:
            break

    name = " ".join(name_parts) if name_parts else first_line[:40]
    return name if name else "Unknown Candidate"


def extract_sections(text: str) -> dict:
    """Extract common resume sections."""
    section_headers = {
        'education': r'(?i)\b(education|academic|qualification|degree)',
        'experience': r'(?i)\b(experience|employment|work\s*history|professional)',
        'skills': r'(?i)\b(skills|technical\s*skills|competencies|technologies)',
        'projects': r'(?i)\b(projects|portfolio|personal\s*projects)',
        'certifications': r'(?i)\b(certifications?|licenses?|credentials)',
        'summary': r'(?i)\b(summary|objective|about\s*me|profile)',
    }

    sections = {}
    for section_name, pattern in section_headers.items():
        match = re.search(pattern, text)
        sections[section_name] = match is not None

    return sections
