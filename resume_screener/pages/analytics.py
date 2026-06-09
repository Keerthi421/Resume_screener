"""Analytics page — charts, visualizations, and deep-dive metrics."""

import streamlit as st
from components.ui import page_header, metric_card
from components.charts import (
    gauge_chart, score_breakdown_radar, candidate_comparison_bar,
    skill_coverage_pie, score_distribution_histogram,
)
from utils.skill_extractor import categorize_skills


def render():
    page_header("Analytics Dashboard", "Visual insights into candidate performance")

    candidates = st.session_state.get("candidates", [])
    if not candidates:
        st.info("No data to display. Analyze resumes first on the **Resume Screening** page.")
        return

    # --- Overview Metrics ---
    scores = [c["overall_score"] for c in candidates]
    match_scores = [c["match_score"] for c in candidates]
    ats_scores = [c["ats_score"] for c in candidates]

    m1, m2, m3, m4 = st.columns(4)
    with m1:
        metric_card("Candidates", str(len(candidates)), color="#4F46E5")
    with m2:
        metric_card("Avg Match", f"{sum(match_scores)/len(match_scores):.1f}%", color="#3B82F6")
    with m3:
        metric_card("Avg ATS", f"{sum(ats_scores)/len(ats_scores):.1f}", color="#10B981")
    with m4:
        all_missing = sum(len(c.get("missing_skills", [])) for c in candidates)
        metric_card("Total Skill Gaps", str(all_missing), color="#EF4444")

    st.markdown("<br>", unsafe_allow_html=True)

    # --- Top Candidate Gauges ---
    if len(candidates) >= 1:
        top = candidates[0]  # Already sorted by overall score
        st.markdown(f"#### Top Candidate: {top['name']}")
        g1, g2, g3 = st.columns(3)
        with g1:
            st.plotly_chart(gauge_chart(top["match_score"], "Match Score"),
                            use_container_width=True)
        with g2:
            st.plotly_chart(gauge_chart(top["ats_score"], "ATS Score"),
                            use_container_width=True)
        with g3:
            st.plotly_chart(gauge_chart(top["overall_score"], "Overall Score"),
                            use_container_width=True)

    # --- Comparison & Distribution ---
    st.markdown("#### Candidate Comparison")
    c1, c2 = st.columns([3, 2])
    with c1:
        fig = candidate_comparison_bar(candidates)
        st.plotly_chart(fig, use_container_width=True)
    with c2:
        fig = score_distribution_histogram(scores, "Overall Score Distribution")
        st.plotly_chart(fig, use_container_width=True)

    # --- Skill Analysis ---
    st.markdown("#### Skill Coverage Overview")

    # Per-candidate skill coverage
    for candidate in candidates[:5]:  # Show top 5
        with st.expander(f"📊 {candidate['name']} — Score: {candidate['overall_score']}%"):
            sc1, sc2 = st.columns([1, 2])
            with sc1:
                matched_count = len(candidate.get("matched_skills", []))
                missing_count = len(candidate.get("missing_skills", []))
                fig = skill_coverage_pie(matched_count, max(missing_count, 0))
                st.plotly_chart(fig, use_container_width=True)
            with sc2:
                fig = score_breakdown_radar(candidate["breakdown"])
                st.plotly_chart(fig, use_container_width=True)

            # Categorized skills
            if candidate.get("matched_skills"):
                categorized = categorize_skills(candidate["matched_skills"])
                st.markdown("**Matched Skills by Category**")
                for category, skills in sorted(categorized.items()):
                    st.write(f"**{category}:** {', '.join(skills)}")

    # --- Aggregate Skill Gaps ---
    st.markdown("#### Common Skill Gaps Across Candidates")
    all_missing = {}
    for c in candidates:
        for skill in c.get("missing_skills", []):
            all_missing[skill] = all_missing.get(skill, 0) + 1

    if all_missing:
        sorted_gaps = sorted(all_missing.items(), key=lambda x: x[1], reverse=True)[:15]
        import plotly.graph_objects as go
        fig = go.Figure(go.Bar(
            x=[count for _, count in sorted_gaps],
            y=[skill.title() for skill, _ in sorted_gaps],
            orientation='h',
            marker_color='#EF4444',
        ))
        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#E2E8F0"),
            margin=dict(l=20, r=20, t=10, b=20),
            height=max(250, len(sorted_gaps) * 30),
            xaxis=dict(title="# Candidates Missing", gridcolor="#33415533"),
            yaxis=dict(autorange="reversed"),
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.success("No common skill gaps found!")
