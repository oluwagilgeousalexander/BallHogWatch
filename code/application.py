'''app.py - Ball Hog Watch Streamlit Application
the front facing application for ball hog watch, a data analytics tool
that measures ball dominance and value in the NBA 2026-27 season'''

import streamlit as st
import pandas as pd
from build import mergeMasterDataFrame
from analysis import addPossesionRate, addValueScore, ballHogScore, getAllBallHogs
from visualizer import plotLeaderboard, plotBallHogScatter

# page config
st.set_page_config(
    page_title="Ball Hog Watch 🏀",
    page_icon="🏀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# custom css for splash
st.markdown("""
    <style>
    .main-header {
        font-size: 3.5rem;
        font-weight: 900;
        color: #FF6B35;
        text-align: center;
        letter-spacing: -2px;
        line-height: 1.1;
        padding: 20px 0 0 0;
    }
    .sub-header {
        font-size: 1.1rem;
        color: #888888;
        text-align: center;
        padding-bottom: 30px;
        font-style: italic;
    }
    .metric-card {
        background-color: #1a1a1a;
        border-radius: 10px;
        padding: 20px;
        text-align: center;
        border: 1px solid #333333;
    }
    .metric-label {
        font-size: 0.8rem;
        color: #888888;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    .metric-value {
        font-size: 2rem;
        font-weight: 700;
        color: #FF6B35;
    }
    .stApp {
        background-color: #0d0d0d;
    }
    .block-container {
        padding-top: 1rem;
    }
    div[data-testid="stMetricValue"] {
        color: #FF6B35;
        font-size: 2rem;
    }
    </style>
""", unsafe_allow_html=True)

# cache data
@st.cache_data
def loadData():
    df = mergeMasterDataFrame()
    df = addPossesionRate(df)
    df = addValueScore(df)
    df = ballHogScore(df)
    return df

# splash header
st.markdown('<p class="main-header">🏀 BALL HOG WATCH</p>', 
            unsafe_allow_html=True)
st.markdown('<p class="sub-header">measuring ball dominance and value in the NBA — 2026-27</p>', 
            unsafe_allow_html=True)

st.divider()

# load data
with st.spinner("loading player data..."):
    df = loadData()
    ball_hogs = getAllBallHogs(df)

# top metrics row
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Biggest Ball Hog",
        ball_hogs.iloc[0]['PLAYER_NAME'].split()[-1],
        f"Score: {ball_hogs.iloc[0]['BALL_HOG_SCORE']}"
    )
with col2:
    st.metric(
        "Ball Hog Candidates",
        len(ball_hogs),
        f"of {len(df)} qualified players"
    )
with col3:
    worst = ball_hogs[ball_hogs['VALUE_SCORE'] == ball_hogs['VALUE_SCORE'].min()].iloc[0]
    st.metric(
        "Worst Value Ball Hog",
        worst['PLAYER_NAME'].split()[-1],
        f"Value: {worst['VALUE_SCORE']}"
    )
with col4:
    best = ball_hogs[ball_hogs['VALUE_SCORE'] == ball_hogs['VALUE_SCORE'].max()].iloc[0]
    st.metric(
        "Best Value Ball Hog",
        best['PLAYER_NAME'].split()[-1],
        f"Value: {best['VALUE_SCORE']}"
    )

st.divider()

# main tabs
tab1, tab2, tab3 = st.tabs(["📊 The Scatter", "🏆 Leaderboard", "🔍 Player Lookup"])

with tab1:
    st.subheader("Value vs Dominance")
    st.caption("Dot size = salary. Green = positive value. Red = negative value.")
    fig = plotBallHogScatter(ball_hogs)
    st.pyplot(fig)
    st.markdown("""
    **How to read this:**
    - **Top right** — Justified Dominance: earns their ball hog status
    - **Bottom right** — Certified Ball Hog: dominates but doesn't produce
    - **Top left** — Efficient Role Player: low usage, high value
    - **Bottom left** — Replacement Level
    """)

with tab2:
    st.subheader("Top 20 Ball Hogs")
    st.caption("Green = positive value score. Red = negative.")
    fig = plotLeaderboard(ball_hogs)
    st.pyplot(fig)
    
    st.subheader("Full Rankings")
    st.dataframe(
        ball_hogs[['PLAYER_NAME', 'USG_PCT', 'POSSESSION_RATE',
                   'AST_PCT', 'BALL_HOG_SCORE', 'VALUE_SCORE', 'SALARY']]
        .round(2)
        .reset_index(drop=True),
        use_container_width=True,
        height=400
    )

with tab3:
    st.subheader("Look Up Any Player")
    
    col1, col2 = st.columns([2, 1])
    with col1:
        player_input = st.text_input("", 
                                      placeholder="Search player name...",
                                      label_visibility="collapsed")
    with col2:
        search = st.button("Search 🔍", use_container_width=True)
    
    if player_input:
        result = df[df['PLAYER_NAME'].str.contains(
            player_input, case=False, na=False)]
        
        if not result.empty:
            player = result.iloc[0]
            
            # player card
            st.markdown(f"### {player['PLAYER_NAME']}")
            
            c1, c2, c3, c4 = st.columns(4)
            with c1:
                st.metric("Ball Hog Score", player['BALL_HOG_SCORE'])
            with c2:
                st.metric("Value Score", player['VALUE_SCORE'])
            with c3:
                st.metric("Usage Rate", f"{player['USG_PCT']*100:.1f}%")
            with c4:
                st.metric("Salary", f"${player['SALARY']:,.0f}")
            
            c5, c6, c7 = st.columns(3)
            with c5:
                st.metric("Possession Rate", player['POSSESSION_RATE'])
            with c6:
                st.metric("AST%", f"{player['AST_PCT']*100:.1f}%")
            with c7:
                st.metric("Net Rating", player['NET_RATING'])
            
            # verdict
            st.markdown("---")
            if player['BALL_HOG_SCORE'] >= ball_hogs['BALL_HOG_SCORE'].median():
                if player['VALUE_SCORE'] >= ball_hogs['VALUE_SCORE'].median():
                    verdict = "✅ **Justified Dominance** — earning their ball hog status"
                    color = "green"
                else:
                    verdict = "🚨 **Certified Ball Hog** — not earning their dominance"
                    color = "red"
            else:
                if player['VALUE_SCORE'] >= ball_hogs['VALUE_SCORE'].median():
                    verdict = "💎 **Efficient Role Player** — high value, low usage"
                    color = "green"
                else:
                    verdict = "📉 **Replacement Level** — low usage, low value"
                    color = "gray"
            
            st.markdown(f"**Verdict:** {verdict}")
        else:
            st.warning("Player not found — try their last name")

st.divider()

# footer
st.markdown("""
<div style='text-align: center; color: #444444; font-size: 0.8rem; padding: 20px'>
    Ball Hog Watch 2026-27 · Data: NBA API + Basketball Reference · 
    Built with Python, Pandas, Matplotlib & Streamlit
</div>
""", unsafe_allow_html=True)