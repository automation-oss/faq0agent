"""
Configuration management for the BillingParadise Marketing Agent backend.
"""
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    """Application configuration"""
    
    # Server settings
    HOST = os.getenv("HOST", "0.0.0.0")
    PORT = int(os.getenv("PORT", 5000))
    
    # Ollama settings
    OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
    OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "gemma3:1b")
    
    # Web scraping settings
    BILLINGPARADISE_BASE_URL = os.getenv("BILLINGPARADISE_BASE_URL", "https://www.billingparadise.com")
    CACHE_EXPIRY_SECONDS = int(os.getenv("CACHE_EXPIRY_SECONDS", 3600))
    
    # CORS settings
    ALLOWED_ORIGINS = os.getenv("ALLOWED_ORIGINS", "http://localhost:5173,http://localhost:3000").split(",")
    
    # Request settings
    REQUEST_TIMEOUT = 10
    MAX_RETRIES = 3
    
    # Response settings
    MAX_RESPONSE_LENGTH = 500  # Keep responses short and concise
    
config = Config()
