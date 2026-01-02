"""
BillingParadise Marketing Agent Backend
FastAPI server with LangChain and Ollama integration
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

from config import config
from routes.chat_routes import router as chat_router
from utils.logger import logger

# Create FastAPI app
app = FastAPI(
    title="BillingParadise Marketing Agent API",
    description="AI-powered marketing chatbot for BillingParadise.com",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=config.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routes
app.include_router(chat_router)


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "BillingParadise Marketing Agent API",
        "version": "1.0.0",
        "status": "running"
    }


@app.on_event("startup")
async def startup_event():
    """Startup event handler"""
    logger.info("=" * 60)
    logger.info("BillingParadise Marketing Agent Backend Starting...")
    logger.info(f"Ollama URL: {config.OLLAMA_BASE_URL}")
    logger.info(f"Ollama Model: {config.OLLAMA_MODEL}")
    logger.info(f"Server: {config.HOST}:{config.PORT}")
    logger.info("=" * 60)


@app.on_event("shutdown")
async def shutdown_event():
    """Shutdown event handler"""
    logger.info("BillingParadise Marketing Agent Backend Shutting Down...")


def main():
    """Run the server"""
    uvicorn.run(
        "main:app",
        host=config.HOST,
        port=config.PORT,
        reload=True,  # Enable auto-reload during development
        log_level="info"
    )


if __name__ == "__main__":
    main()
