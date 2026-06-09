"""Candidate Ranking page — leaderboard with search and filters."""

import streamlit as st
import pandas as pd
from components.ui import page_header, metric_card
from components.charts import candidate_comparison_bar


def render():
    page_header("Candidate Ranking", "Compare and filter all analyzed candidates")

    candidates = st.session_state.get("candidates", [])
    if not candidates:
        st.info("No candidates analyzed yet. Go to **Resume Screening** to upload and process resumes.")
        return

    # --- Filters ---
    st.markdown("#### Filters")
    f1, f2, f3 = st.columns(3)
    with f1:
        search_query = st.text_input("🔍 Search by name", placeholder="Type candidate name...")
    with f2:
        min_score = st.slider("Minimum Overall Score", 0, 100, 0)
    with f3:
        # Collect all skills across candidates
        all_skills = set()
        for c in candidates:
            all_skills.update(c.get("matched_skills", set()))
            all_skills.update(c.get("missing_skills", set()))
        skill_filter = st.multiselect("Filter by skills", sorted(s.title() for s in all_skills))

    # Apply filters
    filtered = candidates
    if search_query:
        filtered = [c for c in filtered if search_query.lower() in c["name"].lower()]
    if min_score > 0:
        filtered = [c for c in filtered if c["overall_score"] >= min_score]
    if skill_filter:
        skill_filter_lower = {s.lower() for s in skill_filter}
        filtered = [c for c in filtered
                    if skill_filter_lower & c.get("matched_skills", set())]

    # --- Summary metrics ---
    if filtered:
        m1, m2, m3, m4 = st.columns(4)
        scores = [c["overall_score"] for c in filtered]
        with m1:
            metric_card("Total Candidates", str(len(filtered)), color="#4F46E5")
        with m2:
            metric_card("Avg Score", f"{sum(scores)/len(scores):.1f}%", color="#3B82F6")
        with m3:
            metric_card("Top Score", f"{max(scores)}%", color="#10B981")
        with m4:
            metric_card("Lowest Score", f"{min(scores)}%", color="#F59E0B")

        st.markdown("<br>", unsafe_allow_html=True)

    # --- Leaderboard Table ---
    st.markdown("#### Leaderboard")
    if not filtered:
        st.warning("No candidates match the current filters.")
        return

    # Build DataFrame
    rows = []
    for c in filtered:
        rows.append({
            "Rank": c["rank"],
            "Candidate": c["name"],
            "Match Score (%)": c["match_score"],
            "ATS Score": c["ats_score"],
            "Overall (%)": c["overall_score"],
            "Matched Skills": len(c.get("matched_skills", [])),
            "Missing Skills": len(c.get("missing_skills", [])),
        })

    df = pd.DataFrame(rows)

    # Sort options
    sort_col = st.selectbox(
        "Sort by",
        ["Overall (%)", "Match Score (%)", "ATS Score", "Matched Skills", "Missing Skills"],
        index=0,
    )
    ascending = st.checkbox("Ascending order", value=False)
    df = df.sort_values(sort_col, ascending=ascending).reset_index(drop=True)

    # Style the dataframe
    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True,
        column_config={
            "Rank": st.column_config.NumberColumn("Rank", width="small"),
            "Candidate": st.column_config.TextColumn("Candidate", width="medium"),
            "Match Score (%)": st.column_config.ProgressColumn(
                "Match Score", min_value=0, max_value=100, format="%.1f%%"),
            "ATS Score": st.column_config.ProgressColumn(
                "ATS Score", min_value=0, max_value=100, format="%.1f"),
            "Overall (%)": st.column_config.ProgressColumn(
                "Overall", min_value=0, max_value=100, format="%.1f%%"),
        },
    )

    # --- Comparison Chart ---
    st.markdown("#### Visual Comparison")
    fig = candidate_comparison_bar(filtered)
    st.plotly_chart(fig, use_container_width=True)
