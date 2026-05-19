import pandas as pd
from sklearn.ensemble import IsolationForest
import joblib
import os
from preprocess import preprocess_data

def train_model():
    X_scaled, y, scaler = preprocess_data('machine_learning/dataset/network_traffic.csv')
    
    # Isolation Forest
    model = IsolationForest(n_estimators=100, contamination=0.05, random_state=42)
    model.fit(X_scaled)
    
    os.makedirs('backend/trained_model', exist_ok=True)
    joblib.dump(model, 'backend/trained_model/isolation_forest.pkl')
    print("Model training complete. Model saved.")

if __name__ == "__main__":
    train_model()
