"""Plotly chart components for the analytics dashboard."""

import plotly.graph_objects as go
import plotly.express as px
from typing import Dict, List, Any


COLORS = {
    "primary": "#4F46E5",
    "success": "#10B981",
    "warning": "#F59E0B",
    "danger": "#EF4444",
    "info": "#3B82F6",
    "bg": "#0F172A",
    "card_bg": "#1E293B",
    "text": "#E2E8F0",
    "muted": "#94A3B8",
}

LAYOUT_DEFAULTS = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(color=COLORS["text"], family="Inter, sans-serif"),
    margin=dict(l=20, r=20, t=40, b=20),
)


def gauge_chart(value: float, title: str, max_val: float = 100) -> go.Figure:
    """Create a gauge/speedometer chart."""
    if value >= 70:
        bar_color = COLORS["success"]
    elif value >= 50:
        bar_color = COLORS["warning"]
    else:
        bar_color = COLORS["danger"]

    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=value,
        title=dict(text=title, font=dict(size=16, color=COLORS["text"])),
        number=dict(suffix="%", font=dict(size=28, color=COLORS["text"])),
        gauge=dict(
            axis=dict(range=[0, max_val], tickcolor=COLORS["muted"]),
            bar=dict(color=bar_color, thickness=0.7),
            bgcolor=COLORS["card_bg"],
            bordercolor=COLORS["muted"],
            steps=[
                dict(range=[0, 40], color="#EF444422"),
                dict(range=[40, 70], color="#F59E0B22"),
                dict(range=[70, 100], color="#10B98122"),
            ],
        ),
    ))
    fig.update_layout(**LAYOUT_DEFAULTS, height=250)
    return fig


def score_breakdown_radar(breakdown: Dict[str, float]) -> go.Figure:
    """Create a radar chart of ATS score breakdown."""
    categories = list(breakdown.keys())
    values = list(breakdown.values())
    # Close the polygon
    categories.append(categories[0])
    values.append(values[0])

    fig = go.Figure(go.Scatterpolar(
        r=values,
        theta=categories,
        fill='toself',
        fillcolor=f"{COLORS['primary']}33",
        line=dict(color=COLORS["primary"], width=2),
        marker=dict(size=6, color=COLORS["primary"]),
    ))
    fig.update_layout(
        **LAYOUT_DEFAULTS,
        height=350,
        polar=dict(
            bgcolor="rgba(0,0,0,0)",
            radialaxis=dict(range=[0, 100], showticklabels=True,
                            tickfont=dict(size=10, color=COLORS["muted"]),
                            gridcolor=COLORS["muted"] + "33"),
            angularaxis=dict(tickfont=dict(size=11, color=COLORS["text"]),
                             gridcolor=COLORS["muted"] + "33"),
        ),
    )
    return fig


def candidate_comparison_bar(candidates: List[Dict[str, Any]]) -> go.Figure:
    """Create a grouped bar chart comparing candidates."""
    names = [c["name"][:20] for c in candidates]
    match_scores = [c.get("match_score", 0) for c in candidates]
    ats_scores = [c.get("ats_score", 0) for c in candidates]

    fig = go.Figure()
    fig.add_trace(go.Bar(
        name="Match Score", x=names, y=match_scores,
        marker_color=COLORS["primary"], text=match_scores, textposition='auto',
    ))
    fig.add_trace(go.Bar(
        name="ATS Score", x=names, y=ats_scores,
        marker_color=COLORS["info"], text=ats_scores, textposition='auto',
    ))
    fig.update_layout(
        **LAYOUT_DEFAULTS,
        barmode='group',
        height=400,
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        xaxis=dict(tickangle=-30),
        yaxis=dict(range=[0, 105], gridcolor=COLORS["muted"] + "22"),
    )
    return fig


def skill_coverage_pie(matched: int, missing: int) -> go.Figure:
    """Create a donut chart showing skill coverage."""
    fig = go.Figure(go.Pie(
        labels=["Matched", "Missing"],
        values=[matched, missing],
        hole=0.65,
        marker=dict(colors=[COLORS["success"], COLORS["danger"]]),
        textinfo="label+percent",
        textfont=dict(size=13),
    ))
    fig.update_layout(**LAYOUT_DEFAULTS, height=300, showlegend=False)
    fig.add_annotation(
        text=f"<b>{matched}</b><br>matched",
        showarrow=False,
        font=dict(size=14, color=COLORS["text"]),
    )
    return fig


def score_distribution_histogram(scores: List[float], title: str = "Score Distribution") -> go.Figure:
    """Create a histogram of candidate scores."""
    fig = go.Figure(go.Histogram(
        x=scores,
        nbinsx=10,
        marker_color=COLORS["primary"],
        opacity=0.85,
    ))
    fig.update_layout(
        **LAYOUT_DEFAULTS,
        height=300,
        title=dict(text=title, font=dict(size=14)),
        xaxis=dict(title="Score", gridcolor=COLORS["muted"] + "22"),
        yaxis=dict(title="Count", gridcolor=COLORS["muted"] + "22"),
    )
    return fig
