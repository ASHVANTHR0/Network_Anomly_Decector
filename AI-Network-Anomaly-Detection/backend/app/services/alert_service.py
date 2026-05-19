class AlertService:
    def trigger_alert(self, anomaly_data, score):
        print(f"!!! ALERT !!! Anomaly detected! Score: {score}")
        # In a real system, this would send an email or push notification
        # For now, we just log it to the console.
        return True
