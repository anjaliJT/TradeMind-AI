from fastapi import FastAPI
from app.api.document_routes import router as document_router

app = FastAPI(
    title="TradeMind AI",
    version="1.0.0",
    description="An AI-powered trading assistant that provides insights and recommendations based on market data.",
)

@app.get("/")
def root():
    return { "message": "TradeMind AI is up and running!" }

app.include_router(
    document_router,
    prefix="/documents",
    tags=["documents"]
)