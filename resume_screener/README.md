# AI Resume Screening & Candidate Ranking System

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-FF4B4B?logo=streamlit&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)
![NLP](https://img.shields.io/badge/NLP-Sentence%20Transformers-blueviolet)
![FAISS](https://img.shields.io/badge/Search-FAISS-orange)

A production-ready, AI-powered resume screening application that helps recruiters automatically analyze resumes against job descriptions, rank candidates, identify skill gaps, and generate ATS-style feedback — all through an intuitive Streamlit dashboard.

## The Problem

Recruiters often receive hundreds of resumes for a single job opening. Manually screening each one is time-consuming, inconsistent, and prone to bias. This tool automates the process using NLP and semantic matching to deliver objective, data-driven candidate evaluations in seconds.

## Key Features

### Resume Processing
- **Multi-PDF Upload** — Upload and analyze multiple resumes simultaneously
- **Smart Text Extraction** — Robust PDF parsing with automatic text cleaning
- **Candidate Name Detection** — Heuristic-based name extraction from resume headers
- **Section Detection** — Identifies Education, Experience, Skills, Projects, Certifications, and Summary sections

### Skill Analysis
- **150+ Skill Database** — Covers Programming Languages, Web Frameworks, Data Science & ML, Databases, Cloud & DevOps, Tools & Platforms, and Soft Skills
- **Matched Skills** — Skills found in both the resume and JD
- **Missing Skills** — Required JD skills absent from the resume
- **Additional Skills** — Extra skills the candidate brings beyond JD requirements
- **Skill Coverage %** — Quantified skill alignment metric

### Semantic JD Matching
- **Sentence Transformers** — Uses `all-MiniLM-L6-v2` to generate dense embeddings for resumes and job descriptions
- **FAISS Vector Search** — Efficient similarity search when ranking multiple candidates
- **Cosine Similarity** — Semantic match percentage between resume and JD content

### ATS Scoring Engine (100-point scale)
| Category | Weight | What It Measures |
|---|---|---|
| Keyword Match | 40% | Presence of required skills from the JD |
| Experience Relevance | 25% | Action verbs, years of experience, relevance indicators |
| Education Match | 15% | Degree level, university mention, relevant field of study |
| Resume Completeness | 10% | Presence of standard sections (Education, Skills, Projects, Experience) |
| Formatting Quality | 10% | Contact info, LinkedIn/GitHub links, appropriate length |

### Candidate Ranking
- **Auto-Ranked Leaderboard** — Candidates sorted by weighted overall score (50% match + 50% ATS)
- **Search & Filter** — Filter by name, minimum score, or specific skills
- **Sortable Columns** — Sort by any metric (Match Score, ATS Score, Overall, Skill counts)
- **Visual Comparison** — Side-by-side grouped bar charts

### AI Resume Feedback
- **Strengths** — What the candidate does well relative to the JD
- **Weaknesses** — Gaps and areas of concern
- **Recommendations** — Actionable suggestions to improve the resume

### Analytics Dashboard
- **Gauge Charts** — Match Score, ATS Score, and Overall Score gauges
- **Radar Chart** — ATS breakdown across all 5 scoring categories
- **Skill Coverage Donut** — Visual matched vs. missing skill ratio
- **Score Distribution Histogram** — Spread of candidate scores
- **Common Skill Gaps** — Horizontal bar chart of most frequently missing skills across all candidates

### Export Reports
- **CSV Export** — Spreadsheet with all scores, skills, and recommendations
- **PDF Export** — Professional formatted report with ranking table and per-candidate details (powered by ReportLab)

## Tech Stack

| Layer | Technology |
|---|---|
| **Frontend** | Streamlit, Plotly |
| **NLP / ML** | Sentence Transformers (`all-MiniLM-L6-v2`), FAISS, spaCy |
| **PDF Processing** | pdfplumber |
| **Data** | Pandas, NumPy, scikit-learn |
| **PDF Generation** | ReportLab |
| **Language** | Python 3.10+ |

## Project Structure

```
resume_screener/
│
├── app.py                      # Main entry point — sidebar navigation & routing
├── requirements.txt            # Python dependencies
├── README.md
│
├── .streamlit/
│   └── config.toml             # Dark indigo theme configuration
│
├── pages/
│   ├── home.py                 # Landing page — feature cards & how-it-works
│   ├── screening.py            # Resume upload, JD input, analysis results
│   ├── ranking.py              # Leaderboard with search, filters, sorting
│   ├── analytics.py            # Plotly dashboard — gauges, radar, bars, histograms
│   └── reports.py              # CSV & PDF export with preview
│
├── components/
│   ├── ui.py                   # Reusable cards, badges, score bars, feedback panels
│   └── charts.py               # Plotly chart factory functions
│
├── utils/
│   ├── pdf_parser.py           # PDF text extraction, cleaning, section detection
│   ├── skill_extractor.py      # 150+ skill database, matching, categorization
│   ├── embeddings.py           # Sentence Transformers model loading & FAISS ranking
│   ├── scorer.py               # 5-category ATS scoring engine
│   ├── feedback.py             # AI feedback generation (strengths/weaknesses/recs)
│   └── export.py               # CSV and PDF report builders
│
├── models/                     # Reserved for custom model artifacts
├── data/
│   ├── sample_jd.txt           # Sample job description for testing
│   └── sample_resumes/         # 3 sample resume text files
│       ├── sample_resume_1.txt
│       ├── sample_resume_2.txt
│       └── sample_resume_3.txt
└── assets/                     # Reserved for images and static files
```

## Getting Started

### Prerequisites
- Python 3.10 or higher
- pip package manager

### Installation

```bash
# Clone the repository
git clone https://github.com/Keerthi421/Resume_screener.git
cd Resume_screener

# Create and activate virtual environment (recommended)
python -m venv venv
source venv/bin/activate        # Linux/Mac
venv\Scripts\activate           # Windows

# Install dependencies
pip install -r requirements.txt

# Download spaCy language model
python -m spacy download en_core_web_sm

# Launch the application
python -m streamlit run app.py
```

The app opens at **http://localhost:8501**. The Sentence Transformers model (~80MB) downloads automatically on first run and is cached for subsequent sessions.

## Usage

1. **Upload Resumes** — Go to *Resume Screening* and upload one or more PDF resumes
2. **Add Job Description** — Paste a JD, upload a JD PDF, or load the built-in sample
3. **Analyze** — Click *Analyze Resumes* to run the full pipeline
4. **Review** — Switch between candidate tabs to see scores, skills, ATS breakdown, and feedback
5. **Rank** — Go to *Candidate Ranking* for the leaderboard with filters
6. **Visualize** — Check *Analytics* for interactive charts and skill gap analysis
7. **Export** — Download CSV or PDF reports from the *Reports* page

## How the Scoring Works

```
Overall Score = (Semantic Match Score × 0.5) + (ATS Score × 0.5)
```

- **Semantic Match Score** — Cosine similarity between the resume and JD embeddings (Sentence Transformers)
- **ATS Score** — Weighted sum of 5 category scores (keyword match, experience, education, completeness, formatting)

## Sample Data

The project includes 3 sample resumes and a sample JD for immediate testing:

| Sample | Profile | Key Skills |
|---|---|---|
| Resume 1 | Senior Python Developer, 6 yrs | FastAPI, Django, Docker, AWS, PostgreSQL |
| Resume 2 | Full-Stack Developer, 3 yrs | Django, React, MySQL, Heroku |
| Resume 3 | ML Engineer, 4 yrs | PyTorch, TensorFlow, NLP, FastAPI, AWS |
| Sample JD | Senior Python Developer | Python, FastAPI, Docker, K8s, AWS, PostgreSQL |

## License

This project is licensed under the MIT License.

## Author

**Keerthi** — [GitHub](https://github.com/Keerthi421)
