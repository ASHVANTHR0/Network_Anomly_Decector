# Full AI Prompt to Generate Entire Project

Act as a senior AI Engineer, Cybersecurity Expert, Full Stack Developer, Machine Learning Engineer, and System Architect.

Generate the COMPLETE production-level project source code for the following system.

---

# PROJECT TITLE

AI-Based Intelligent Network Anomaly Detection and Real-Time Alert System Using Machine Learning

---

# PROJECT OBJECTIVE

Build a real-time AI-powered cybersecurity monitoring system that:

- Monitors network traffic
- Detects abnormal behavior using Machine Learning
- Uses Isolation Forest algorithm
- Generates instant alerts
- Displays anomalies in a modern dashboard
- Provides FastAPI APIs
- Uses Vue.js frontend with Tailwind CSS
- Supports scalable enterprise architecture

---

# COMPLETE TECH STACK

## Frontend

- Vue.js 3
- Vite
- Tailwind CSS
- Axios
- Pinia
- Vue Router
- Chart.js
- Heroicons

## Backend

- Python
- FastAPI
- Uvicorn
- Pydantic

## Machine Learning

- Scikit-learn
- Isolation Forest
- Pandas
- NumPy
- Joblib
- StandardScaler

## Database

- SQLite

## DevOps / Deployment

- Docker
- Docker Compose
- GitHub

---

# PROJECT STRUCTURE

Generate the complete project using this structure.

```text
AI-Network-Anomaly-Detection/
│
├── backend/
│   │
│   ├── app/
│   │   ├── main.py
│   │   │
│   │   ├── api/
│   │   │   └── routes/
│   │   │       └── predict.py
│   │   │
│   │   ├── services/
│   │   │   ├── anomaly_service.py
│   │   │   ├── preprocessing_service.py
│   │   │   └── alert_service.py
│   │   │
│   │   ├── models/
│   │   │   └── anomaly_log.py
│   │   │
│   │   ├── database/
│   │   │   └── database.py
│   │   │
│   │   ├── schemas/
│   │   │   └── prediction_schema.py
│   │   │
│   │   └── utils/
│   │       └── logger.py
│   │
│   ├── trained_model/
│   │   ├── isolation_forest.pkl
│   │   └── scaler.pkl
│   │
│   ├── requirements.txt
│   └── Dockerfile
│
├── machine_learning/
│   │
│   ├── dataset/
│   │   └── network_traffic.csv
│   │
│   ├── train_model.py
│   ├── preprocess.py
│   ├── evaluate_model.py
│   └── save_model.py
│
├── frontend/
│   │
│   ├── public/
│   │
│   ├── src/
│   │   │
│   │   ├── assets/
│   │   │
│   │   ├── components/
│   │   │   ├── Navbar.vue
│   │   │   ├── Sidebar.vue
│   │   │   ├── AlertCard.vue
│   │   │   ├── TrafficChart.vue
│   │   │   └── StatsCard.vue
│   │   │
│   │   ├── views/
│   │   │   ├── Dashboard.vue
│   │   │   └── Logs.vue
│   │   │
│   │   ├── router/
│   │   │   └── index.js
│   │   │
│   │   ├── store/
│   │   │   └── anomalyStore.js
│   │   │
│   │   ├── services/
│   │   │   └── api.js
│   │   │
│   │   ├── App.vue
│   │   ├── main.js
│   │   └── style.css
│   │
│   ├── package.json
│   ├── vite.config.js
│   ├── tailwind.config.js
│   └── Dockerfile
│
├── alerts/
│   ├── email_alert.py
│   └── notification_service.py
│
├── docker-compose.yml
├── README.md
├── .gitignore
└── requirements.txt