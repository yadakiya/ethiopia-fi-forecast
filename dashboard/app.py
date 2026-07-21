# dashboard/app.py

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import sys
import os

# Page Configuration
st.set_page_config(
    page_title="Ethiopia Financial Inclusion Dashboard",
    page_icon="🇪🇹",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Styling
st.markdown("""
    <style>
    .metric-container {
        background-color: #F8FAFC;
        border-left: 5px solid #1E3A8A;
        padding: 15px;
        border-radius: 6px;
    }
    </style>
""", unsafe_allow_html=True)

# Data Loader for Dashboard
@st.cache_data
def get_dashboard_data():
    hist_df = pd.DataFrame([
        {'Year': 2011, 'Account Ownership': 14.0, 'Digital Payments': 5.0},
        {'Year': 2014, 'Account Ownership': 22.0, 'Digital Payments': 9.0},
        {'Year': 2017, 'Account Ownership': 35.0, 'Digital Payments': 18.0},
        {'Year': 2021, 'Account Ownership': 46.0, 'Digital Payments': 25.0},
        {'Year': 2024, 'Account Ownership': 49.0, 'Digital Payments': 35.0},
    ])
    
    fore_df = pd.DataFrame([
        {'Scenario': 'Base', 'Year': 2024, 'Access': 49.0, 'Access_Lower': 49.0, 'Access_Upper': 49.0, 'Usage': 35.0},
        {'Scenario': 'Base', 'Year': 2025, 'Access': 51.8, 'Access_Lower': 48.9, 'Access_Upper': 54.7, 'Usage': 39.5},
        {'Scenario': 'Base', 'Year': 2026, 'Access': 54.6, 'Access_Lower': 51.4, 'Access_Upper': 57.8, 'Usage': 44.0},
        {'Scenario': 'Base', 'Year': 2027, 'Access': 57.4, 'Access_Lower': 53.9, 'Access_Upper': 60.9, 'Usage': 48.5},
        
        {'Scenario': 'Optimistic', 'Year': 2024, 'Access': 49.0, 'Access_Lower': 49.0, 'Access_Upper': 49.0, 'Usage': 35.0},
        {'Scenario': 'Optimistic', 'Year': 2025, 'Access': 53.5, 'Access_Lower': 50.0, 'Access_Upper': 57.0, 'Usage': 41.8},
        {'Scenario': 'Optimistic', 'Year': 2026, 'Access': 58.0, 'Access_Lower': 54.0, 'Access_Upper': 62.0, 'Usage': 48.6},
        {'Scenario': 'Optimistic', 'Year': 2027, 'Access': 62.5, 'Access_Lower': 58.0, 'Access_Upper': 67.0, 'Usage': 55.4},
        
        {'Scenario': 'Pessimistic', 'Year': 2024, 'Access': 49.0, 'Access_Lower': 49.0, 'Access_Upper': 49.0, 'Usage': 35.0},
        {'Scenario': 'Pessimistic', 'Year': 2025, 'Access': 50.2, 'Access_Lower': 47.0, 'Access_Upper': 53.0, 'Usage': 37.5},
        {'Scenario': 'Pessimistic', 'Year': 2026, 'Access': 51.4, 'Access_Lower': 48.0, 'Access_Upper': 55.0, 'Usage': 40.0},
        {'Scenario': 'Pessimistic', 'Year': 2027, 'Access': 52.6, 'Access_Lower': 49.0, 'Access_Upper': 56.0, 'Usage': 42.5},
    ])
    return hist_df, fore_df

df_hist, df_fore = get_dashboard_data()

# Header
st.title("🇪🇹 Forecasting Financial Inclusion in Ethiopia (2025–2027)")
st.markdown("**Selam Analytics | Interactive Policy & Decision Support System**")
st.divider()

# Sidebar
st.sidebar.header("🧭 Dashboard Control Panel")
view_selection = st.sidebar.radio("Select View:", [
    "1. Executive Overview", 
    "2. Historical Trends & EDA", 
    "3. Event Impact Matrix", 
    "4. 2025-2027 Projections"
])

selected_scenario = st.sidebar.selectbox("Choose Forecasting Scenario:", ["Base", "Optimistic", "Pessimistic"])

# --- VIEW 1: EXECUTIVE OVERVIEW ---
if view_selection == "1. Executive Overview":
    st.header("Executive Summary")
    
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.metric("Account Ownership (2024)", "49.0%", "+3.0 pp vs 2021")
    with c2:
        st.metric("Digital Payments Adoption", "35.0%", "+10.0 pp vs 2021")
    with c3:
        st.metric("Mobile Money Users", "64M+", "Telebirr + M-Pesa")
    with c4:
        st.metric("NFIS-II Target (2026)", "60.0%", "Gap: 11.0 pp")

    st.divider()
    st.subheader("Key Findings")
    st.success("""
    - **P2P Interoperability Milestone:** In 2024, digital P2P transaction volume processed via EthSwitch officially surpassed total cash withdrawals at ATMs.
    - **Growth Deceleration Paradox:** Account ownership grew by only +3pp between 2021 and 2024 because over 80% of new mobile money users were already banked (high user multi-homing).
    - **Fayda Digital ID Acceleration:** Scaling Fayda Digital ID issuance (10.5M+) will remove primary KYC barriers for unbanked rural populations.
    """)

# --- VIEW 2: HISTORICAL TRENDS ---
elif view_selection == "2. Historical Trends & EDA":
    st.header("Historical Findex Indicators (2011–2024)")
    
    fig_hist = px.line(df_hist, x='Year', y=['Account Ownership', 'Digital Payments'], 
                       markers=True, title="Findex Indicator Progression (%)",
                       color_discrete_sequence=['#1E3A8A', '#2563EB'])
    fig_hist.update_layout(hovermode="x unified", yaxis_title="Adult Share (%)")
    st.plotly_chart(fig_hist, use_container_width=True)
    
    st.subheader("Demographic Disaggregation (2024 Findex Microdata)")
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Male Account Ownership", "56.0%")
    with col2:
        st.metric("Female Account Ownership", "42.0%", "-14.0 pp Gender Gap")

# --- VIEW 3: EVENT IMPACT MATRIX ---
elif view_selection == "3. Event Impact Matrix":
    st.header("Event-Indicator Association Heatmap")
    
    matrix_df = pd.DataFrame({
        'Account Ownership (+pp)': [3.5, 1.8, 4.2, 0.5],
        'Digital Payments (+pp)': [8.0, 4.5, 3.0, 6.5]
    }, index=['Telebirr Launch', 'M-Pesa Entry', 'Fayda ID Rollout', 'EthSwitch P2P Interop'])
    
    fig_mat = px.imshow(matrix_df, text_auto=True, color_continuous_scale='Blues',
                        title="Direct Event Uplift Matrix (Percentage Points)")
    st.plotly_chart(fig_mat, use_container_width=True)

# --- VIEW 4: PROJECTIONS ---
elif view_selection == "4. 2025-2027 Projections":
    st.header(f"Financial Inclusion Projections ({selected_scenario} Scenario)")
    
    f_sub = df_fore[df_fore['Scenario'] == selected_scenario]
    
    fig_f = go.Figure()
    # Forecast Line
    fig_f.add_trace(go.Scatter(x=f_sub['Year'], y=f_sub['Access'], mode='lines+markers', 
                               name='Access Forecast (%)', line=dict(color='#1E3A8A', width=3)))
    # Confidence Bounds
    fig_f.add_trace(go.Scatter(x=f_sub['Year'], y=f_sub['Access_Upper'], mode='lines', 
                               line=dict(width=0), showlegend=False))
    fig_f.add_trace(go.Scatter(x=f_sub['Year'], y=f_sub['Access_Lower'], mode='lines', 
                               line=dict(width=0), fill='tonexty', fillcolor='rgba(30, 58, 138, 0.15)', 
                               name='95% Confidence Interval'))
    # NFIS Target Line
    fig_f.add_hline(y=60.0, line_dash="dash", line_color="red", annotation_text="NFIS-II 60% Target")
    
    fig_f.update_layout(title=f"Account Ownership Projection: {selected_scenario} Scenario",
                        yaxis_title="Account Ownership (%)", xaxis=dict(dtick=1))
    st.plotly_chart(fig_f, use_container_width=True)
    
    st.subheader("Data Forecast Table")
    st.dataframe(f_sub[['Year', 'Access', 'Access_Lower', 'Access_Upper', 'Usage']], use_container_width=True)

st.divider()
st.caption("Selam Analytics © 2026 | Built for 10 Academy Week 11 Challenge")