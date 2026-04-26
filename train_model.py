"""
Model Training for World Happiness Prediction
Trains multiple models and selects the best one
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, cross_val_score, GridSearchCV
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.linear_model import Ridge, Lasso
from sklearn.svm import SVR
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error
import joblib
import warnings
warnings.filterwarnings('ignore')

print("=" * 60)
print("🌍 WORLD HAPPINESS - MODEL TRAINING")
print("=" * 60)

# Load preprocessed data
df = pd.read_csv('cleaned_happiness_data.csv')
feature_cols = joblib.load('features.pkl')

# Prepare features and target
X = df[feature_cols]
y = df['happiness_score']

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print(f"\n📁 Training set: {X_train.shape[0]} samples")
print(f"📁 Test set: {X_test.shape[0]} samples")
print(f"📊 Features: {feature_cols}")

# ============================================
# TRAIN MULTIPLE MODELS
# ============================================
print("\n" + "=" * 60)
print("🤖 MODEL COMPARISON")
print("=" * 60)

models = {
    'Random Forest': RandomForestRegressor(n_estimators=100, random_state=42),
    'Gradient Boosting': GradientBoostingRegressor(n_estimators=100, random_state=42),
    'Ridge Regression': Ridge(alpha=1.0),
    'Lasso Regression': Lasso(alpha=0.01)
}

results = {}

for name, model in models.items():
    print(f"\n🚀 Training {name}...")
    
    # Cross-validation
    cv_scores = cross_val_score(model, X_train, y_train, cv=5, scoring='r2')
    
    # Train on full training set
    model.fit(X_train, y_train)
    
    # Predict on test set
    y_pred = model.predict(X_test)
    
    # Metrics
    r2 = r2_score(y_test, y_pred)
    mae = mean_absolute_error(y_test, y_pred)
    rmse = np.sqrt(mean_squared_error(y_test, y_pred))
    
    results[name] = {
        'cv_mean': cv_scores.mean(),
        'cv_std': cv_scores.std(),
        'r2': r2,
        'mae': mae,
        'rmse': rmse,
        'model': model
    }
    
    print(f"  CV R²: {cv_scores.mean():.4f} (+/- {cv_scores.std():.4f})")
    print(f"  Test R²: {r2:.4f}")
    print(f"  MAE: {mae:.3f}")
    print(f"  RMSE: {rmse:.3f}")

# ============================================
# SELECT BEST MODEL
# ============================================
print("\n" + "=" * 60)
print("🏆 BEST MODEL SELECTION")
print("=" * 60)

best_model_name = max(results, key=lambda x: results[x]['r2'])
best_model = results[best_model_name]['model']

print(f"\n✅ Best Model: {best_model_name}")
print(f"✅ Test R² Score: {results[best_model_name]['r2']:.4f}")
print(f"✅ Mean Absolute Error: {results[best_model_name]['mae']:.3f}")

# ============================================
# HYPERPARAMETER TUNING (for best model)
# ============================================
print("\n" + "=" * 60)
print("⚙️ HYPERPARAMETER TUNING")
print("=" * 60)

if best_model_name == 'Random Forest':
    param_grid = {
        'n_estimators': [100, 200, 300],
        'max_depth': [10, 15, 20, None],
        'min_samples_split': [2, 5, 10]
    }
    
    grid_search = GridSearchCV(
        RandomForestRegressor(random_state=42),
        param_grid,
        cv=5,
        scoring='r2',
        n_jobs=-1
    )
    
    grid_search.fit(X_train, y_train)
    
    print(f"\n✅ Best parameters: {grid_search.best_params_}")
    print(f"✅ Best CV score: {grid_search.best_score_:.4f}")
    
    final_model = grid_search.best_estimator_
else:
    final_model = best_model

# ============================================
# FINAL EVALUATION
# ============================================
print("\n" + "=" * 60)
print("📊 FINAL MODEL EVALUATION")
print("=" * 60)

final_model.fit(X_train, y_train)
y_pred_final = final_model.predict(X_test)

final_r2 = r2_score(y_test, y_pred_final)
final_mae = mean_absolute_error(y_test, y_pred_final)
final_rmse = np.sqrt(mean_squared_error(y_test, y_pred_final))

print(f"\n🎯 Final Model Performance:")
print(f"  R² Score: {final_r2:.4f} ({final_r2*100:.1f}% variance explained)")
print(f"  Mean Absolute Error: {final_mae:.3f} points")
print(f"  Root Mean Square Error: {final_rmse:.3f} points")

# Feature importance
if hasattr(final_model, 'feature_importances_'):
    importance_df = pd.DataFrame({
        'feature': feature_cols,
        'importance': final_model.feature_importances_
    }).sort_values('importance', ascending=False)
    
    print(f"\n⭐ Feature Importance:")
    for idx, row in importance_df.iterrows():
        bar = '█' * int(row['importance'] * 50)
        print(f"  {row['feature']:20s}: {row['importance']:.4f} {bar}")

# ============================================
# SAVE FINAL MODEL
# ============================================
print("\n" + "=" * 60)
print("💾 SAVING FINAL MODEL")
print("=" * 60)

joblib.dump(final_model, 'model.pkl')
print("✅ Model saved as 'model.pkl'")

# Save model metadata
metadata = {
    'model_name': best_model_name,
    'r2_score': final_r2,
    'mae': final_mae,
    'rmse': final_rmse,
    'features': feature_cols,
    'training_samples': len(X_train)
}
joblib.dump(metadata, 'model_metadata.pkl')
print("✅ Model metadata saved")

print("\n" + "=" * 60)
print("✨ MODEL TRAINING COMPLETE!")
print("=" * 60)
print("\nNow run: streamlit run app.py")