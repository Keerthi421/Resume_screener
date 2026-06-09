"""Home page — project overview and quick start guide."""

import streamlit as st
from components.ui import page_header


def render():
    page_header("AI Resume Screening System",
                "Intelligent candidate analysis powered by NLP & semantic matching")

    # Hero section
    col1, col2, col3, col4 = st.columns(4)
    features = [
        ("📄", "Smart Parsing", "Extract text from PDF resumes automatically"),
        ("🎯", "Skill Matching", "Compare skills against job requirements"),
        ("📊", "ATS Scoring", "Score resumes across 5 weighted categories"),
        ("🏆", "Auto Ranking", "Rank candidates by overall fit"),
    ]
    for col, (icon, title, desc) in zip([col1, col2, col3, col4], features):
        with col:
            st.markdown(f"""
            <div style="background:#1E293B; border:1px solid #334155; border-radius:12px;
                        padding:24px; text-align:center; min-height:180px;">
                <div style="font-size:2.5rem; margin-bottom:12px;">{icon}</div>
                <h4 style="color:#818CF8; margin:0 0 8px 0;">{title}</h4>
                <p style="color:#94A3B8; font-size:0.85rem; margin:0;">{desc}</p>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # How it works
    st.markdown("### How It Works")
    steps = [
        ("1", "Upload Resumes", "Upload one or multiple PDF resumes for analysis."),
        ("2", "Add Job Description", "Paste or upload the target job description."),
        ("3", "AI Analysis", "System extracts skills, computes embeddings, and scores each resume."),
        ("4", "Review Results", "View rankings, skill gaps, ATS scores, and AI-generated feedback."),
    ]
    cols = st.columns(4)
    for col, (num, title, desc) in zip(cols, steps):
        with col:
            st.markdown(f"""
            <div style="text-align:center; padding:16px;">
                <div style="background:#4F46E5; color:white; width:40px; height:40px;
                            border-radius:50%; display:inline-flex; align-items:center;
                            justify-content:center; font-weight:700; font-size:1.1rem;
                            margin-bottom:12px;">{num}</div>
                <h4 style="color:#F1F5F9; margin:0 0 6px 0; font-size:1rem;">{title}</h4>
                <p style="color:#94A3B8; font-size:0.83rem; margin:0;">{desc}</p>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Tech stack
    with st.expander("🛠️ Technology Stack", expanded=False):
        c1, c2 = st.columns(2)
        with c1:
            st.markdown("""
            **NLP & ML**
            - Sentence Transformers (all-MiniLM-L6-v2)
            - FAISS for vector similarity search
            - spaCy for NLP processing
            - Custom skill extraction engine
            """)
        with c2:
            st.markdown("""
            **Frontend & Data**
            - Streamlit dashboard
            - Plotly interactive charts
            - Pandas data processing
            - ReportLab PDF generation
            """)

    # Quick start
    st.info("👈 Navigate to **Resume Screening** in the sidebar to get started!")
