"""
Country Comparator Page - Compare multiple countries
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import joblib

st.set_page_config(page_title="Country Comparator", page_icon="📈", layout="wide")

@st.cache_data
def load_data():
    return pd.read_csv('cleaned_happiness_data.csv')

df = load_data()
features = joblib.load('features.pkl')

st.title("📈 Country Comparator")
st.markdown("Compare happiness metrics across multiple countries")

# Country selection
countries = st.multiselect(
    "Select countries to compare",
    df['country'].tolist(),
    default=df.nlargest(3, 'happiness_score')['country'].tolist()
)

if countries:
    comparison_df = df[df['country'].isin(countries)]
    
    # Radar chart for comparison
    fig = go.Figure()
    
    for _, row in comparison_df.iterrows():
        fig.add_trace(go.Scatterpolar(
            r=[row['happiness_score']] + [row[f] for f in features],
            theta=['Happiness'] + [f.replace('_', ' ').title() for f in features],
            fill='toself',
            name=row['country']
        ))
    
    fig.update_layout(
        polar=dict(radialaxis=dict(visible=True, range=[0, 10])),
        showlegend=True,
        title="Country Comparison Radar Chart",
        height=600
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Detailed table
    st.subheader("Detailed Comparison")
    display_cols = ['country', 'happiness_score'] + features
    st.dataframe(comparison_df[display_cols].style.format(precision=3))