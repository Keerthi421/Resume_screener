"""
AI Resume Screening & Candidate Ranking System
Main entry point with sidebar navigation.
"""

import streamlit as st

st.set_page_config(
    page_title="AI Resume Screener",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Global styles
st.markdown("""
<style>
    /* Hide default hamburger & footer */
    #MainMenu, footer {visibility: hidden;}
    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1E293B 0%, #0F172A 100%);
    }
    /* Button styling */
    .stButton > button {
        border-radius: 8px;
        font-weight: 600;
        transition: all 0.2s;
    }
    /* Tab styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
    }
    .stTabs [data-baseweb="tab"] {
        border-radius: 8px 8px 0 0;
        padding: 8px 20px;
    }
    /* Card-like containers */
    [data-testid="stExpander"] {
        border-radius: 12px;
        border: 1px solid #334155;
    }
    /* File uploader */
    [data-testid="stFileUploader"] {
        border-radius: 12px;
    }
    div[data-testid="stMetric"] {
        background: #1E293B;
        border: 1px solid #334155;
        border-radius: 12px;
        padding: 16px;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if "candidates" not in st.session_state:
    st.session_state.candidates = []
if "jd_text" not in st.session_state:
    st.session_state.jd_text = ""
if "processed" not in st.session_state:
    st.session_state.processed = False

# Sidebar navigation
with st.sidebar:
    st.markdown("""
    <div style="text-align:center; padding:20px 0;">
        <h2 style="color:#818CF8; margin:0;">📄 AI Resume</h2>
        <h3 style="color:#818CF8; margin:0;">Screener</h3>
        <p style="color:#94A3B8; font-size:0.8rem; margin-top:8px;">
            Intelligent Candidate Analysis
        </p>
    </div>
    """, unsafe_allow_html=True)
    st.divider()

    page = st.radio(
        "Navigation",
        ["🏠 Home", "📋 Resume Screening", "🏆 Candidate Ranking",
         "📊 Analytics", "📥 Reports"],
        label_visibility="collapsed",
    )

    st.divider()
    if st.session_state.candidates:
        st.success(f"✓ {len(st.session_state.candidates)} candidates loaded")
    else:
        st.info("Upload resumes to begin")

    st.caption("Built with Streamlit + Sentence Transformers")

# Page routing
if page == "🏠 Home":
    from pages import home
    home.render()
elif page == "📋 Resume Screening":
    from pages import screening
    screening.render()
elif page == "🏆 Candidate Ranking":
    from pages import ranking
    ranking.render()
elif page == "📊 Analytics":
    from pages import analytics
    analytics.render()
elif page == "📥 Reports":
    from pages import reports
    reports.render()
