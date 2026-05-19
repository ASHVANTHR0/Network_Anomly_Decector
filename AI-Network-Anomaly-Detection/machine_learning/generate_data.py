import pandas as pd
import numpy as np
import os

def generate_dataset(n_samples=1000, n_anomalies=50):
    # Features: duration, protocol_type (encoded), service (encoded), flag (encoded), 
    # src_bytes, dst_bytes, count, srv_count, same_srv_rate, diff_srv_rate
    
    np.random.seed(42)
    
    # Normal traffic
    normal_data = {
        'duration': np.random.uniform(0, 0.1, n_samples),
        'src_bytes': np.random.uniform(100, 500, n_samples),
        'dst_bytes': np.random.uniform(100, 500, n_samples),
        'count': np.random.randint(1, 10, n_samples),
        'srv_count': np.random.randint(1, 10, n_samples),
        'same_srv_rate': np.random.uniform(0.9, 1.0, n_samples),
        'diff_srv_rate': np.random.uniform(0, 0.1, n_samples),
        'label': 0  # 0 for normal
    }
    
    # Anomalous traffic (e.g., DoS, scanning)
    anomaly_data = {
        'duration': np.random.uniform(0.5, 2.0, n_anomalies),
        'src_bytes': np.random.uniform(1000, 5000, n_anomalies),
        'dst_bytes': np.random.uniform(0, 100, n_anomalies),
        'count': np.random.randint(50, 200, n_anomalies),
        'srv_count': np.random.randint(1, 5, n_anomalies),
        'same_srv_rate': np.random.uniform(0.1, 0.5, n_anomalies),
        'diff_srv_rate': np.random.uniform(0.5, 1.0, n_anomalies),
        'label': 1  # 1 for anomaly
    }
    
    df_normal = pd.DataFrame(normal_data)
    df_anomaly = pd.DataFrame(anomaly_data)
    
    df = pd.concat([df_normal, df_anomaly]).sample(frac=1).reset_index(drop=True)
    
    os.makedirs('machine_learning/dataset', exist_ok=True)
    df.to_csv('machine_learning/dataset/network_traffic.csv', index=False)
    print(f"Dataset generated with {len(df)} samples and saved to machine_learning/dataset/network_traffic.csv")

if __name__ == "__main__":
    generate_dataset()
