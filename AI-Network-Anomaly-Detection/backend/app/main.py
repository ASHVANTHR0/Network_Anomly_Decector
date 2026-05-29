import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, JSONResponse
from .database.database import engine, Base
from .api.routes import predict, auth, chat
from .models import user  # noqa: F401 — ensures User table is created

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="AI Network Anomaly Detection System")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routes
app.include_router(predict.router, prefix="/api/v1", tags=["prediction"])
app.include_router(auth.router, prefix="/api/v1/auth", tags=["auth"])
app.include_router(chat.router, prefix="/api/v1", tags=["chat"])

# Define the path to the frontend build
FRONTEND_PATH = os.path.join(os.path.dirname(__file__), "..", "..", "frontend", "dist")

# Serve static files (assets like JS, CSS)
if os.path.exists(FRONTEND_PATH):
    app.mount("/assets", StaticFiles(directory=os.path.join(FRONTEND_PATH, "assets")), name="static")

    @app.get("/{full_path:path}")
    async def serve_frontend(full_path: str):
        # If the path looks like an API call, it should have been caught by the router above.
        # Otherwise, serve index.html for SPA routing.
        if full_path.startswith("api/"):
            return JSONResponse(status_code=404, content={"detail": "Not Found"})
        
        file_path = os.path.join(FRONTEND_PATH, full_path)
        if os.path.isfile(file_path):
            return FileResponse(file_path)
        
        return FileResponse(os.path.join(FRONTEND_PATH, "index.html"))
else:
    @app.get("/")
    def read_root():
        return {"message": "Welcome to AI Network Anomaly Detection System API (Frontend build not found)"}
