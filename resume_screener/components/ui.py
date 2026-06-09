"""Reusable UI components for the dashboard."""

import streamlit as st
from typing import Dict, List, Set


def metric_card(label: str, value: str, delta: str = "", color: str = "#4F46E5"):
    """Render a styled metric card."""
    delta_html = ""
    if delta:
        delta_color = "#10B981" if not delta.startswith("-") else "#EF4444"
        delta_html = f'<div style="color:{delta_color}; font-size:0.85rem; margin-top:4px;">{delta}</div>'

    st.markdown(f"""
    <div style="
        background: linear-gradient(135deg, {color}22, {color}11);
        border: 1px solid {color}44;
        border-radius: 12px;
        padding: 20px;
        text-align: center;
    ">
        <div style="color: #94A3B8; font-size: 0.85rem; text-transform: uppercase;
                    letter-spacing: 0.05em; margin-bottom: 8px;">{label}</div>
        <div style="color: #F1F5F9; font-size: 2rem; font-weight: 700;">{value}</div>
        {delta_html}
    </div>
    """, unsafe_allow_html=True)


def skill_badges(skills: Set[str], color: str = "#4F46E5", label: str = ""):
    """Render skill badges."""
    if label:
        st.markdown(f"**{label}**")
    if not skills:
        st.caption("None found")
        return

    badges_html = " ".join(
        f'<span style="display:inline-block; background:{color}33; color:{color}; '
        f'border:1px solid {color}66; border-radius:20px; padding:4px 12px; '
        f'margin:3px; font-size:0.8rem; font-weight:500;">{s.title()}</span>'
        for s in sorted(skills)
    )
    st.markdown(badges_html, unsafe_allow_html=True)


def score_bar(label: str, score: float, max_score: float = 100):
    """Render a horizontal score bar."""
    pct = min(score / max_score * 100, 100)
    if pct >= 70:
        bar_color = "#10B981"
    elif pct >= 50:
        bar_color = "#F59E0B"
    else:
        bar_color = "#EF4444"

    st.markdown(f"""
    <div style="margin-bottom: 12px;">
        <div style="display:flex; justify-content:space-between; margin-bottom:4px;">
            <span style="color:#CBD5E1; font-size:0.85rem;">{label}</span>
            <span style="color:#F1F5F9; font-weight:600;">{score:.0f}/{max_score:.0f}</span>
        </div>
        <div style="background:#334155; border-radius:8px; height:10px; overflow:hidden;">
            <div style="background:{bar_color}; width:{pct}%; height:100%; border-radius:8px;
                        transition: width 0.5s ease;"></div>
        </div>
    </div>
    """, unsafe_allow_html=True)


def feedback_section(feedback: Dict[str, List[str]]):
    """Render feedback with colored sections."""
    sections = [
        ("Strengths", feedback.get("strengths", []), "#10B981", "✓"),
        ("Weaknesses", feedback.get("weaknesses", []), "#EF4444", "✗"),
        ("Recommendations", feedback.get("recommendations", []), "#3B82F6", "→"),
    ]
    for title, items, color, icon in sections:
        if items:
            st.markdown(f"#### {title}")
            for item in items:
                st.markdown(f"""
                <div style="background:{color}15; border-left:3px solid {color};
                            padding:10px 14px; margin:6px 0; border-radius:0 8px 8px 0;
                            color:#E2E8F0; font-size:0.9rem;">
                    <span style="color:{color}; font-weight:600;">{icon}</span> {item}
                </div>
                """, unsafe_allow_html=True)


def page_header(title: str, subtitle: str = ""):
    """Render a consistent page header."""
    st.markdown(f"""
    <div style="margin-bottom: 24px;">
        <h1 style="margin:0; color:#F1F5F9; font-size:2rem;">{title}</h1>
        <p style="color:#94A3B8; margin-top:4px; font-size:1rem;">{subtitle}</p>
    </div>
    """, unsafe_allow_html=True)
