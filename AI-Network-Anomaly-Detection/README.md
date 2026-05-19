# AI-Based Intelligent Network Anomaly Detection System

A production-level cybersecurity monitoring system that uses Machine Learning to detect abnormal network behavior in real-time.

## Features

- **Real-Time Monitoring**: Analyzes network traffic patterns as they arrive.
- **ML-Powered Detection**: Uses the Isolation Forest algorithm to identify anomalies.
- **Modern Dashboard**: Built with Vue.js 3, Tailwind CSS, and Chart.js for visualization.
- **Instant Alerts**: Integrated alerting service for threat notification.
- **Scalable Architecture**: Decoupled frontend and backend with Docker support.

## Tech Stack

- **Backend**: FastAPI, SQLAlchemy, SQLite, Pydantic.
- **Frontend**: Vue.js 3, Vite, Tailwind CSS, Pinia, Axios, Lucide Icons.
- **Machine Learning**: Scikit-learn (Isolation Forest), Pandas, NumPy, Joblib.
- **DevOps**: Docker, Docker Compose.

## Getting Started

### Prerequisites

- Python 3.10+
- Node.js 18+
- Docker (optional)

### Backend Setup

1. Navigate to the `backend` directory.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the application:
   ```bash
   uvicorn app.main:app --reload
   ```

### Frontend Setup

1. Navigate to the `frontend` directory.
2. Install dependencies:
   ```bash
   npm install
   ```
3. Start the development server:
   ```bash
   npm run dev
   ```

### Machine Learning (Training)

If you want to retrain the model:
1. Navigate to `machine_learning`.
2. Run the training script:
   ```bash
   python train_model.py
   ```

### Using Docker

Run the entire stack with a single command:
```bash
docker-compose up --build
```

## API Documentation

Once the backend is running, visit:
- Swagger UI: `http://localhost:8000/docs`
- Redoc: `http://localhost:8000/redoc`

## Project Structure

```text
AI-Network-Anomaly-Detection/
├── backend/            # FastAPI Application
├── frontend/           # Vue.js 3 Application
├── machine_learning/    # Model Training Scripts
├── alerts/             # Notification Services
└── docker-compose.yml  # Orchestration
```
