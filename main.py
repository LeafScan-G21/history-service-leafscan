from fastapi import FastAPI
from routes.history import router as history_router

app = FastAPI(
    title="LeafScan API",
    description="API for LeafScan app",
    version="1.0.0"
)

# Include the history routes
app.include_router(history_router)
