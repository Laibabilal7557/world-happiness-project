"""
Data Preprocessing Pipeline for World Happiness Dataset (2019)
Handles cleaning, feature engineering, and validation
"""

import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
import joblib

def load_and_clean_data(filepath='happiness_2023.csv'):
    """
    Load the dataset and perform cleaning operations
    """
    print("=" * 60)
    print("🌍 WORLD HAPPINESS DATA PREPROCESSING")
    print("=" * 60)
    
    # Load data
    df = pd.read_csv(filepath)
    print(f"\n✅ Loaded {df.shape[0]} rows and {df.shape[1]} columns")
    
    # Display original columns
    print(f"\n📋 Original columns: {list(df.columns)}")
    
    # For 2019 dataset - column mapping
    column_mapping = {
        'Country or region': 'country',
        'Country': 'country',
        'Score': 'happiness_score',
        'Happiness score': 'happiness_score',
        'GDP per capita': 'gdp',
        'Social support': 'social_support',
        'Healthy life expectancy': 'life_expectancy',
        'Freedom to make life choices': 'freedom',
        'Generosity': 'generosity',
        'Perceptions of corruption': 'corruption'
    }
    
    df.rename(columns=column_mapping, inplace=True)
    
    # Keep only needed columns
    needed_cols = ['country', 'happiness_score', 'gdp', 'social_support', 
                   'life_expectancy', 'freedom', 'generosity', 'corruption']
    
    available_cols = [col for col in needed_cols if col in df.columns]
    df = df[available_cols]
    
    print(f"\n✅ Using columns: {available_cols}")
    
    # Handle missing values
    for col in available_cols:
        if col != 'country':
            df[col].fillna(df[col].median(), inplace=True)
    
    print(f"\n📊 After cleaning: {df.shape[0]} rows")
    print(f"📊 Happiness score range: {df['happiness_score'].min():.2f} - {df['happiness_score'].max():.2f}")
    print(f"📊 Mean happiness: {df['happiness_score'].mean():.2f}")
    
    return df

def create_features(df):
    """
    Create additional derived features
    """
    print("\n" + "=" * 60)
    print("🔧 FEATURE ENGINEERING")
    print("=" * 60)
    
    # Create tier categories
    df['happiness_tier'] = pd.cut(df['happiness_score'], 
                                   bins=[0, 4, 6, 8, 10],
                                   labels=['Very Low', 'Low', 'Medium', 'High'])
    
    print(f"\n✅ Created happiness_tier feature")
    
    # Print distribution
    print("\n📊 Happiness Tier Distribution:")
    for tier in ['Very Low', 'Low', 'Medium', 'High']:
        count = (df['happiness_tier'] == tier).sum()
        print(f"  {tier}: {count} countries")
    
    return df

def prepare_ml_data(df):
    """
    Prepare data for machine learning
    """
    print("\n" + "=" * 60)
    print("🤖 ML DATA PREPARATION")
    print("=" * 60)
    
    # Feature columns for prediction
    feature_cols = ['gdp', 'social_support', 'life_expectancy', 'freedom', 'generosity', 'corruption']
    
    # Keep only available features
    feature_cols = [col for col in feature_cols if col in df.columns]
    
    if not feature_cols:
        print("❌ No feature columns available for ML!")
        return None, None, None
    
    X = df[feature_cols]
    y = df['happiness_score']
    
    # Scale features
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    
    print(f"\n✅ Features for ML: {feature_cols}")
    print(f"✅ X shape: {X_scaled.shape}")
    print(f"✅ y shape: {y.shape}")
    
    return X_scaled, y, feature_cols, scaler

def save_processed_data(df, scaler, feature_cols):
    """
    Save processed data and artifacts
    """
    print("\n" + "=" * 60)
    print("💾 SAVING PROCESSED DATA")
    print("=" * 60)
    
    # Save cleaned data
    df.to_csv('cleaned_happiness_data.csv', index=False)
    print("✅ Saved cleaned_happiness_data.csv")
    
    # Save scaler
    joblib.dump(scaler, 'scaler.pkl')
    print("✅ Saved scaler.pkl")
    
    # Save feature columns
    joblib.dump(feature_cols, 'features.pkl')
    print("✅ Saved features.pkl")
    
    # Save summary statistics
    summary = {
        'total_countries': len(df),
        'mean_happiness': df['happiness_score'].mean(),
        'median_happiness': df['happiness_score'].median(),
        'std_happiness': df['happiness_score'].std(),
        'top_country': df.loc[df['happiness_score'].idxmax(), 'country'],
        'top_score': df['happiness_score'].max(),
        'bottom_country': df.loc[df['happiness_score'].idxmin(), 'country'],
        'bottom_score': df['happiness_score'].min()
    }
    
    joblib.dump(summary, 'summary_stats.pkl')
    print("✅ Saved summary_stats.pkl")
    
    return summary

if __name__ == "__main__":
    # Run preprocessing
    df = load_and_clean_data()
    df = create_features(df)
    X, y, feature_cols, scaler = prepare_ml_data(df)
    
    if X is not None:
        # Save processed data
        save_processed_data(df, scaler, feature_cols)
        
        print("\n" + "=" * 60)
        print("✨ DATA PREPROCESSING COMPLETE!")
        print("=" * 60)
        print("\nNow run: python train_model.py")