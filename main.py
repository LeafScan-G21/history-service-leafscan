from fastapi import FastAPI
from routes.history import router as history_router
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="LeafScan API",
    description="API for LeafScan app",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8000", "http://localhost:5173", "http://localhost:8002"],  # Added 5175 for the frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"], 
)

# Include the history routes
app.include_router(history_router)
