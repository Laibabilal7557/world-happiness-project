"""
Detailed Analysis Page - Advanced Visualizations
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import joblib

st.set_page_config(page_title="Detailed Analysis", page_icon="📊", layout="wide")

# Load data
@st.cache_data
def load_data():
    return pd.read_csv('cleaned_happiness_data.csv')

df = load_data()
features = joblib.load('features.pkl')

st.title("📊 Detailed Exploratory Data Analysis")
st.markdown("Advanced visualizations and statistical analysis")

# Scatter plots
st.subheader("Relationship between Features and Happiness")

selected_feature = st.selectbox("Select a feature to analyze", features)

if selected_feature:
    fig = px.scatter(
        df,
        x=selected_feature,
        y='happiness_score',
        text='country',
        title=f"Relationship between {selected_feature} and Happiness Score",
        labels={selected_feature: selected_feature.replace('_', ' ').title()},
        trendline="ols",
        color='happiness_score',
        color_continuous_scale='Viridis'
    )
    fig.update_traces(textposition='top center')
    fig.update_layout(height=600)
    st.plotly_chart(fig, use_container_width=True)

# Parallel coordinates
st.subheader("Parallel Coordinates Plot")
selected_countries = st.multiselect(
    "Select countries to compare",
    df['country'].tolist(),
    default=df.nlargest(5, 'happiness_score')['country'].tolist()[:5]
)

if selected_countries:
    plot_df = df[df['country'].isin(selected_countries)]
    fig = px.parallel_coordinates(
        plot_df,
        dimensions=['happiness_score'] + features,
        color='happiness_score',
        color_continuous_scale='RdYlGn',
        labels={col: col.replace('_', ' ').title() for col in features}
    )
    fig.update_layout(height=600)
    st.plotly_chart(fig, use_container_width=True)