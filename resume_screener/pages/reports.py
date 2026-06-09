"""Reports page — export CSV and PDF reports."""

import streamlit as st
from components.ui import page_header
from utils.export import generate_csv_report, generate_pdf_report


def render():
    page_header("Export Reports", "Download analysis results as CSV or PDF")

    candidates = st.session_state.get("candidates", [])
    if not candidates:
        st.info("No data to export. Analyze resumes first on the **Resume Screening** page.")
        return

    st.markdown(f"**{len(candidates)} candidate(s)** ready for export.")

    # Preview
    st.markdown("#### Report Preview")
    for c in candidates:
        with st.expander(f"#{c['rank']} — {c['name']}  |  Overall: {c['overall_score']}%"):
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Match Score", f"{c['match_score']}%")
            with col2:
                st.metric("ATS Score", f"{c['ats_score']}/100")
            with col3:
                st.metric("Overall", f"{c['overall_score']}%")

            if c.get("matched_skills"):
                st.write(f"**Matched Skills:** {', '.join(sorted(s.title() for s in c['matched_skills']))}")
            if c.get("missing_skills"):
                st.write(f"**Missing Skills:** {', '.join(sorted(s.title() for s in c['missing_skills']))}")
            if c.get("feedback", {}).get("recommendations"):
                st.write("**Top Recommendations:**")
                for rec in c["feedback"]["recommendations"][:3]:
                    st.write(f"• {rec}")

    st.divider()

    # Export buttons
    st.markdown("#### Download Reports")
    col_csv, col_pdf = st.columns(2)

    with col_csv:
        st.markdown("""
        <div style="background:#1E293B; border:1px solid #334155; border-radius:12px;
                    padding:24px; text-align:center;">
            <div style="font-size:2rem; margin-bottom:8px;">📊</div>
            <h4 style="color:#F1F5F9; margin:0 0 8px 0;">CSV Report</h4>
            <p style="color:#94A3B8; font-size:0.85rem;">Spreadsheet-friendly format with all scores and skills.</p>
        </div>
        """, unsafe_allow_html=True)
        csv_data = generate_csv_report(candidates)
        st.download_button(
            label="⬇️ Download CSV",
            data=csv_data,
            file_name="resume_screening_report.csv",
            mime="text/csv",
            use_container_width=True,
        )

    with col_pdf:
        st.markdown("""
        <div style="background:#1E293B; border:1px solid #334155; border-radius:12px;
                    padding:24px; text-align:center;">
            <div style="font-size:2rem; margin-bottom:8px;">📄</div>
            <h4 style="color:#F1F5F9; margin:0 0 8px 0;">PDF Report</h4>
            <p style="color:#94A3B8; font-size:0.85rem;">Professional report with rankings, scores, and recommendations.</p>
        </div>
        """, unsafe_allow_html=True)
        try:
            pdf_data = generate_pdf_report(candidates)
            st.download_button(
                label="⬇️ Download PDF",
                data=pdf_data,
                file_name="resume_screening_report.pdf",
                mime="application/pdf",
                use_container_width=True,
            )
        except ImportError:
            st.warning("Install `reportlab` to enable PDF export: `pip install reportlab`")
