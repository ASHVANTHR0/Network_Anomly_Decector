import joblib
import numpy as np
import os

class PreprocessingService:
    def __init__(self):
        scaler_path = os.path.join(os.path.dirname(__file__), '../../trained_model/scaler.pkl')
        self.scaler = joblib.load(scaler_path)

    def transform(self, data):
        # Convert traffic data to array
        features = np.array([[
            data.duration,
            data.src_bytes,
            data.dst_bytes,
            data.count,
            data.srv_count,
            data.same_srv_rate,
            data.diff_srv_rate
        ]])
        return self.scaler.transform(features)
