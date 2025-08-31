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
    allow_origins=["http://localhost:5173"],  # or ["*"] for all origins (not recommended for production)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"], 
)

# Include the history routes
app.include_router(history_router)
