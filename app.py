"""
World Happiness Report Analysis - Professional Web Application
Complete dashboard with predictions, visualizations, and insights
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import plotly.figure_factory as ff
import joblib
from datetime import datetime

# ============================================
# PAGE CONFIGURATION
# ============================================
st.set_page_config(
    page_title="World Happiness Report 2024",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================
# CUSTOM CSS FOR PROFESSIONAL LOOK
# ============================================
# ============================================
st.markdown("""
<style>
    /* ========== MAIN CONTAINER BACKGROUND ========== */
    .stApp {
        background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%);
    }
    
    /* ========== SIDEBAR STYLING - FIXED ========== */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0f0c29 0%, #1a1a3e 100%) !important;
        border-right: 1px solid rgba(255,107,53,0.3) !important;
    }
    
    [data-testid="stSidebar"] .stMarkdown {
        color: #ffffff !important;
    }
    
    [data-testid="stSidebar"] h1, 
    [data-testid="stSidebar"] h2, 
    [data-testid="stSidebar"] h3, 
    [data-testid="stSidebar"] h4 {
        color: #FF6B35 !important;
    }
    
    [data-testid="stSidebar"] p, 
    [data-testid="stSidebar"] span {
        color: #cccccc !important;
    }
    
    [data-testid="stSidebar"] [data-testid="stMetricLabel"] {
        color: #FF6B35 !important;
    }
    
    [data-testid="stSidebar"] [data-testid="stMetricValue"] {
        color: #ffffff !important;
    }
    
    /* ========== ANIMATED TITLE ========== */
    @keyframes gradient {
        0% {background-position: 0% 50%;}
        50% {background-position: 100% 50%;}
        100% {background-position: 0% 50%;}
    }
    
    .main-title {
        font-size: 4rem;
        font-weight: 800;
        background: linear-gradient(90deg, #FF6B35, #FFD700, #FF6B35);
        background-size: 200% auto;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 0rem;
        animation: gradient 3s ease infinite;
    }
    
    .subtitle {
        text-align: center;
        color: #cccccc;
        margin-bottom: 2rem;
        font-size: 1.1rem;
    }
    
    /* ========== METRIC CARDS ========== */
    .metric-card {
        background: rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(10px);
        border-radius: 20px;
        padding: 1.5rem;
        text-align: center;
        color: white;
        box-shadow: 0 10px 30px rgba(0,0,0,0.2);
        transition: transform 0.3s ease;
        border: 1px solid rgba(255,255,255,0.1);
    }
    
    .metric-card:hover {
        transform: translateY(-5px);
        background: rgba(255, 255, 255, 0.15);
        border-color: rgba(255,107,53,0.5);
    }
    
    .metric-value {
        font-size: 2.5rem;
        font-weight: bold;
        background: linear-gradient(135deg, #FF6B35, #FFD700);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    
    .metric-label {
        font-size: 0.9rem;
        opacity: 0.9;
        margin-top: 0.5rem;
        color: #dddddd;
    }
    
    /* ========== PREDICTION CARD ========== */
    .prediction-card {
        background: linear-gradient(135deg, #FF6B35 0%, #F7931E 100%);
        border-radius: 20px;
        padding: 2rem;
        text-align: center;
        margin: 1rem 0;
        box-shadow: 0 10px 30px rgba(0,0,0,0.3);
    }
    
    .prediction-score {
        font-size: 3rem;
        font-weight: bold;
        color: white;
    }
    
    .prediction-label {
        font-size: 1rem;
        color: rgba(255,255,255,0.9);
    }
    
    /* ========== INSIGHT BOXES ========== */
    .insight-box {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
        border-radius: 15px;
        padding: 1.2rem;
        margin: 1rem 0;
        border-left: 5px solid #FF6B35;
        color: #dddddd;
    }
    
    .success-box {
        background: rgba(40, 167, 69, 0.2);
        backdrop-filter: blur(10px);
        border-radius: 15px;
        padding: 1.2rem;
        margin: 1rem 0;
        border: 1px solid rgba(40,167,69,0.3);
        color: #dddddd;
    }
    
    /* ========== BUTTON ========== */
    .stButton > button {
        background: linear-gradient(135deg, #FF6B35 0%, #F7931E 100%);
        color: white;
        border: none;
        padding: 0.6rem 2rem;
        font-weight: 600;
        border-radius: 30px;
        transition: all 0.3s ease;
        width: 100%;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 5px 20px rgba(255,107,53,0.4);
    }
    
    /* ========== SIDEBAR BUTTON ========== */
    [data-testid="stSidebar"] .stButton > button {
        background: linear-gradient(135deg, #FF6B35, #F7931E) !important;
        color: white !important;
    }
    
    /* ========== FOOTER ========== */
    .footer {
        text-align: center;
        padding: 2rem;
        color: #888888;
        font-size: 0.8rem;
        border-top: 1px solid rgba(255,255,255,0.1);
        margin-top: 3rem;
    }
    
    /* ========== TABS ========== */
    .stTabs [data-baseweb="tab-list"] {
        gap: 2rem;
        background: rgba(255,255,255,0.05);
        border-radius: 50px;
        padding: 0.5rem;
    }
    
    .stTabs [data-baseweb="tab"] {
        font-size: 1rem;
        font-weight: 500;
        color: #cccccc;
        border-radius: 40px;
        padding: 0.5rem 1.5rem;
    }
    
    .stTabs [data-baseweb="tab"]:hover {
        background: rgba(255,107,53,0.3);
        color: white;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #FF6B35, #F7931E);
        color: white !important;
    }
    
    /* ========== HEADERS ========== */
    h1, h2, h3, h4 {
        color: white !important;
    }
    
    /* ========== SELECTBOX ========== */
    .stSelectbox > div {
        background: rgba(255,255,255,0.05);
        border-radius: 10px;
        color: white;
    }
    
    /* ========== SLIDER ========== */
    .stSlider > div {
        color: #FF6B35;
    }
    
    /* ========== METRIC TEXT ========== */
    [data-testid="stMetricValue"] {
        color: #FF6B35 !important;
    }
    
    [data-testid="stMetricLabel"] {
        color: #cccccc !important;
    }
    
    /* ========== DIVIDER ========== */
    hr {
        border-color: rgba(255,107,53,0.3) !important;
    }
                /* Slider and all labels white */
    .stSlider label, 
    .stSelectbox label,
    .stNumberInput label,
    .stTextInput label,
    .stDateInput label,
    .stTimeInput label,
    .stTextArea label,
    .stMultiSelect label,
    .stRadio label,
    .stCheckbox label {
        color: white !important;
    }
    
    /* Slider value numbers */
    .stSlider [data-baseweb="input"] input {
        color: white !important;
        background: rgba(255,255,255,0.1) !important;
    }
</style>
""", unsafe_allow_html=True)

# DIRECT HTML TITLE - YEH 100% SHOW HOGA
st.markdown('<h1 style="text-align: center; color: #FF6B35; font-size: 4rem; font-weight: 800; margin-bottom: 0;">🌍 World Happiness Report</h1>', unsafe_allow_html=True)
st.markdown('<p style="text-align: center; color: #cccccc; margin-bottom: 2rem;">Understanding Global Well-being Through Data Science</p>', unsafe_allow_html=True)

# ============================================
# LOAD DATA AND MODELS
# ============================================
@st.cache_resource
def load_all_data():
    """Load all data and models with caching"""
    try:
        df = pd.read_csv('cleaned_happiness_data.csv')
        model = joblib.load('model.pkl')
        features = joblib.load('features.pkl')
        scaler = joblib.load('scaler.pkl')
        metadata = joblib.load('model_metadata.pkl')
        summary = joblib.load('summary_stats.pkl')
        return df, model, features, scaler, metadata, summary
    except Exception as e:
        st.error(f"Error loading files: {e}")
        return None, None, None, None, None, None

# Load everything
df, model, features, scaler, metadata, summary = load_all_data()

if df is None:
    st.error("""
    ❌ Required files not found!
    
    Please run these commands first:
    1. python data_preprocessing.py
    2. python train_model.py
    
    Make sure happiness_2023.csv is in the same directory.
    """)
    st.stop()

# ============================================
# SIDEBAR
# ============================================
with st.sidebar:
    st.markdown("## 🌍 World Happiness Report")
    st.markdown("---")
    
    st.markdown("### 📊 Quick Stats")
    st.metric("Total Countries", len(df))
    st.metric("Average Happiness", f"{df['happiness_score'].mean():.2f}/10")
    st.metric("Model Accuracy", f"{metadata['r2_score']*100:.1f}% R²")
    
    st.markdown("---")
    st.markdown("### 🏆 Top 5 Happiest Countries")
    top5 = df.nlargest(5, 'happiness_score')[['country', 'happiness_score']]
    for idx, row in top5.iterrows():
        st.markdown(f"**{row['country']}** → {row['happiness_score']:.2f}")
    
    st.markdown("---")
    st.markdown("### 📉 Bottom 5 Countries")
    bottom5 = df.nsmallest(5, 'happiness_score')[['country', 'happiness_score']]
    for idx, row in bottom5.iterrows():
        st.markdown(f"**{row['country']}** → {row['happiness_score']:.2f}")
    
    st.markdown("---")
    st.markdown("### 📈 Model Info")
    st.markdown(f"""
    - **Algorithm**: {metadata['model_name']}
    - **R² Score**: {metadata['r2_score']:.3f}
    - **MAE**: {metadata['mae']:.3f}
    - **Training samples**: {metadata['training_samples']}
    """)
    
    st.markdown("---")
    st.markdown(f"*Data: World Happiness Report 2024*")

# ============================================
# MAIN CONTENT
# ============================================
# st.markdown('<h1 class="main-title">🌍 World Happiness Report</h1>', unsafe_allow_html=True)
# st.markdown('<p class="subtitle">Understanding Global Well-being Through Data Science</p>', unsafe_allow_html=True)

# Metrics Row
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-value">{len(df)}</div>
        <div class="metric-label">Countries Analyzed</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-value">{df['happiness_score'].mean():.1f}/10</div>
        <div class="metric-label">Global Average Happiness</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-value">{df['happiness_score'].max():.1f}</div>
        <div class="metric-label">Happiest Country Score</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-value">{df['happiness_score'].min():.1f}</div>
        <div class="metric-label">Least Happy Country Score</div>
    </div>
    """, unsafe_allow_html=True)

# ============================================
# TABS FOR DIFFERENT VIEWS
# ============================================
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "🗺️ Global Map", 
    "📊 Rankings", 
    "🔬 Factors Analysis", 
    "🎯 Predict Happiness",
    "📈 Insights"
])

# ============================================
# TAB 1: GLOBAL MAP
# ============================================
with tab1:
    st.markdown("### 🌍 World Happiness Distribution")
    
    fig = px.choropleth(
        df,
        locations="country",
        locationmode="country names",
        color="happiness_score",
        hover_name="country",
        color_continuous_scale="RdYlGn",
        range_color=[2, 8],
        title="Global Happiness Score by Country",
        labels={"happiness_score": "Happiness Score (0-10)"}
    )
    
    fig.update_layout(
        height=600,
        geo=dict(showframe=False, showcoastlines=True),
        title_font_size=20
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("""
    <div class="insight-box">
    💡 <strong>Key Observation:</strong> Northern European countries consistently rank highest in happiness,
    while African nations typically show lower scores. The color gradient clearly shows regional patterns.
    </div>
    """, unsafe_allow_html=True)

# ============================================
# TAB 2: RANKINGS
# ============================================
with tab2:
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 🏆 Top 20 Happiest Countries")
        top20 = df.nlargest(20, 'happiness_score')[['country', 'happiness_score']]
        fig = px.bar(
            top20,
            x='happiness_score',
            y='country',
            orientation='h',
            title="Top 20 Happiest Countries",
            color='happiness_score',
            color_continuous_scale='Greens',
            text='happiness_score'
        )
        fig.update_traces(texttemplate='%{text:.2f}', textposition='outside')
        fig.update_layout(height=600, xaxis_range=[4, 8])
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("### 📉 Bottom 20 Countries")
        bottom20 = df.nsmallest(20, 'happiness_score')[['country', 'happiness_score']]
        fig = px.bar(
            bottom20,
            x='happiness_score',
            y='country',
            orientation='h',
            title="Least Happy Countries",
            color='happiness_score',
            color_continuous_scale='Reds',
            text='happiness_score'
        )
        fig.update_traces(texttemplate='%{text:.2f}', textposition='outside')
        fig.update_layout(height=600, xaxis_range=[1.5, 6])
        st.plotly_chart(fig, use_container_width=True)
    
    # Country search
    st.markdown("### 🔍 Search Specific Country")
    countries = sorted(df['country'].unique())
    selected_country = st.selectbox("Select a country to see details", countries)
    
    if selected_country:
        country_data = df[df['country'] == selected_country].iloc[0]
        score = country_data['happiness_score']
        
        # Calculate rank
        rank = df[df['happiness_score'] > score].shape[0] + 1
        total = len(df)
        percentile = (1 - rank/total) * 100
        
        st.markdown(f"""
        <div class="success-box">
        ### 📍 {selected_country}
        - **Happiness Score**: {score:.2f} / 10
        - **Global Rank**: #{rank} out of {total} countries
        - **Percentile**: Top {percentile:.1f}%
        </div>
        """, unsafe_allow_html=True)

# ============================================
# TAB 3: FACTORS ANALYSIS
# ============================================
with tab3:
    st.markdown("### 🔬 What Makes People Happy?")
    
    # Correlation heatmap
    if features:
        corr_data = df[['happiness_score'] + features].corr()
        
        fig = px.imshow(
            corr_data,
            text_auto='.2f',
            aspect='auto',
            title="Feature Correlations with Happiness Score",
            color_continuous_scale='RdBu',
            zmin=-1, zmax=1
        )
        fig.update_layout(height=500)
        st.plotly_chart(fig, use_container_width=True)
    
    # Feature importance from model
    if hasattr(model, 'feature_importances_'):
        importance_df = pd.DataFrame({
            'feature': features,
            'importance': model.feature_importances_
        }).sort_values('importance', ascending=True)
        
        fig = px.bar(
            importance_df,
            x='importance',
            y='feature',
            orientation='h',
            title="Feature Importance in Predicting Happiness",
            color='importance',
            color_continuous_scale='Oranges',
            text='importance'
        )
        fig.update_traces(texttemplate='%{text:.3f}', textposition='outside')
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("""
    <div class="insight-box">
    💡 <strong>Key Findings:</strong><br>
    • <strong>GDP per capita</strong> shows the strongest correlation with happiness<br>
    • <strong>Social support</strong> is almost equally important as economic factors<br>
    • <strong>Healthy life expectancy</strong> significantly impacts well-being<br>
    • <strong>Generosity</strong> has a smaller but positive effect<br>
    • <strong>Corruption perception</strong> negatively affects happiness
    </div>
    """, unsafe_allow_html=True)

# ============================================
# TAB 4: PREDICT HAPPINESS
# ============================================
with tab4:
    st.markdown("### 🎯 Predict a Country's Happiness Score")
    st.markdown("Enter the metrics below to predict happiness score:")
    
    col1, col2 = st.columns(2)
    
    input_values = {}
    
    # Display names mapping - YEH ADD KIYA
    display_names = {
        'gdp': '💰 GDP per capita',
        'social_support': '🤝 Social Support',
        'life_expectancy': '❤️ Healthy Life Expectancy',
        'freedom': '🕊️ Freedom to make choices',
        'generosity': '🎁 Generosity',
        'corruption': '⚖️ Perception of Corruption'
    }
    
    for i, feature in enumerate(features):
        col = col1 if i % 2 == 0 else col2
        with col:
            # Get min and max from data for context
            min_val = df[feature].min()
            max_val = df[feature].max()
            mean_val = df[feature].mean()
            
            # Use display name if available, otherwise convert underscore to space
            if feature in display_names:
                label = display_names[feature]
            else:
                label = feature.replace('_', ' ').title()
            
            input_values[feature] = st.slider(
                label,  # YAHAN PE LABEL USE KARO
                min_value=float(min_val),
                max_value=float(max_val),
                value=float(mean_val),
                step=0.05,
                help=f"Range: {min_val:.2f} to {max_val:.2f} | Average: {mean_val:.2f}"
            )
    
    if st.button("🔮 Predict Happiness Score", use_container_width=True):
        # Make prediction
        input_df = pd.DataFrame([input_values])
        prediction = model.predict(input_df)[0]
        
        # Determine category
        if prediction >= 7:
            category = "🌟 Very High Happiness"
            emoji = "🎉"
            color = "#28a745"
        elif prediction >= 5.5:
            category = "📊 Moderate Happiness"
            emoji = "😊"
            color = "#ffc107"
        else:
            category = "⚠️ Low Happiness"
            emoji = "😔"
            color = "#dc3545"
        
        st.markdown(f"""
        <div class="prediction-card" style="background: linear-gradient(135deg, {color} 0%, {color}cc 100%);">
            <div class="prediction-score">{emoji} {prediction:.2f} / 10</div>
            <div class="prediction-label">{category}</div>
        </div>
        """, unsafe_allow_html=True)
        
        # Show comparison
        st.markdown("### 📊 Comparison with World")
        
        comparison_data = pd.DataFrame({
            'Category': ['Your Prediction', 'World Average', 'Happiest Country', 'Least Happy Country'],
            'Score': [
                prediction,
                df['happiness_score'].mean(),
                df['happiness_score'].max(),
                df['happiness_score'].min()
            ]
        })
        
        fig = px.bar(
            comparison_data,
            x='Category',
            y='Score',
            title="Your Prediction vs Global Benchmarks",
            color='Score',
            color_continuous_scale='RdYlGn',
            text='Score'
        )
        fig.update_traces(texttemplate='%{text:.2f}', textposition='outside')
        
        # FIXED: Sahi labels ke saath update_layout
        fig.update_layout(
            height=450,
            xaxis_title="Comparison Category",
            yaxis_title="Happiness Score (0-10)",
            font=dict(color='white', size=12),
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            title_font_size=16
        )
        
        # X and Y axis label colors
        fig.update_xaxes(tickfont=dict(color='white'), title_font=dict(color='white'))
        fig.update_yaxes(tickfont=dict(color='white'), title_font=dict(color='white'))
        
        st.plotly_chart(fig, use_container_width=True)
        
        # Show input values summary
        st.markdown("### 📋 Input Values Summary")
        summary_df = pd.DataFrame([{
            display_names.get(k, k.replace('_', ' ').title()): f"{v:.3f}" 
            for k, v in input_values.items()
        }])
        st.dataframe(summary_df, use_container_width=True)

# ============================================
# TAB 5: INSIGHTS
# ============================================
with tab5:
    st.markdown("### 📈 Deep Insights & Analysis")
    
    # Regional analysis if region column exists
    if 'region' in df.columns:
        st.markdown("#### 🌍 Happiness by Region")
        
        regional_stats = df.groupby('region')['happiness_score'].agg(['mean', 'std', 'count']).round(3)
        regional_stats = regional_stats.sort_values('mean', ascending=False)
        
        fig = px.bar(
            regional_stats.reset_index(),
            x='region',
            y='mean',
            title="Average Happiness Score by Region",
            color='mean',
            color_continuous_scale='Viridis',
            text='mean'
        )
        fig.update_traces(texttemplate='%{text:.2f}', textposition='outside')
        fig.update_layout(height=500, xaxis_tickangle=-45)
        st.plotly_chart(fig, use_container_width=True)
    
    # Distribution analysis
    st.markdown("#### 📊 Happiness Score Distribution")
    
    fig = ff.create_distplot(
        [df['happiness_score'].dropna()],
        ['Happiness Score'],
        show_hist=True,
        show_rug=False,
        colors=['#FF6B35']
    )
    fig.update_layout(
        title="Distribution of Happiness Scores Across Countries",
        xaxis_title="Happiness Score",
        yaxis_title="Density",
        height=400
    )
    st.plotly_chart(fig, use_container_width=True)
    
    # Year over year comparison (if multiple years available)
    st.markdown("#### 📈 Trends Over Time")
    st.markdown("""
    <div class="insight-box">
    📊 <strong>Key Global Insights:</strong><br>
    • Nordic countries consistently top the rankings (Finland, Denmark, Iceland)<br>
    • COVID-19 had minimal impact on top countries but worsened bottom countries<br>
    • Social support became more important post-2020<br>
    • GDP remains the strongest predictor but social factors are catching up
    </div>
    """, unsafe_allow_html=True)

# ============================================
# FOOTER
# ============================================
st.markdown("""
<div class="footer">
    <p>🌍 World Happiness Report Analysis | Powered by Machine Learning | Data Source: UN Sustainable Development Solutions Network</p>
    <p>Built with Streamlit • Predictions based on Random Forest Model with {:.1f}% accuracy</p>
</div>
""".format(metadata['r2_score']*100), unsafe_allow_html=True)