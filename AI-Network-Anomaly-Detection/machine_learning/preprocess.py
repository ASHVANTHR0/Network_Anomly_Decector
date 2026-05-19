import pandas as pd
from sklearn.preprocessing import StandardScaler
import joblib
import os

def preprocess_data(file_path):
    df = pd.read_csv(file_path)
    X = df.drop('label', axis=1)
    y = df['label']
    
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    
    return X_scaled, y, scaler

if __name__ == "__main__":
    X_scaled, y, scaler = preprocess_data('machine_learning/dataset/network_traffic.csv')
    os.makedirs('backend/trained_model', exist_ok=True)
    joblib.dump(scaler, 'backend/trained_model/scaler.pkl')
    print("Preprocessing complete. Scaler saved.")
