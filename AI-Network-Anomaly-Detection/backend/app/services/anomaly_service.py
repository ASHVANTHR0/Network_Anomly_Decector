import joblib
import os
from .preprocessing_service import PreprocessingService

class AnomalyService:
    def __init__(self):
        model_path = os.path.join(os.path.dirname(__file__), '../../trained_model/isolation_forest.pkl')
        self.model = joblib.load(model_path)
        self.preprocessor = PreprocessingService()

    def predict(self, data):
        scaled_data = self.preprocessor.transform(data)
        # Isolation Forest: -1 for anomaly, 1 for normal
        prediction = self.model.predict(scaled_data)
        score = self.model.decision_function(scaled_data)
        
        is_anomaly = True if prediction[0] == -1 else False
        return is_anomaly, float(score[0])
