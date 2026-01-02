"""
API routes for chat functionality.
"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Dict, Optional, Any

from services.ollama_service import ollama_service
from services.search_service import search_service
from utils.logger import logger

router = APIRouter(prefix="/api", tags=["chat"])


class GenerateRequest(BaseModel):
    """Request model for /api/generate endpoint"""
    message: str
    category: str = "General Healthcare Knowledge"
    history: List[Dict] = []
    searchContext: Optional[Dict] = None
    sourceType: Optional[str] = "none"  # 'billingparadise', 'external', or 'none'


class SearchRequest(BaseModel):
    """Request model for /api/search endpoint"""
    query: str


class APIResponse(BaseModel):
    """Standard API response format"""
    success: bool
    data: Any
    error: Optional[str] = None


@router.post("/generate")
async def generate_response(request: GenerateRequest):
    """
    Generate AI response using Ollama.
    
    Args:
        request: GenerateRequest with message, category, history, searchContext, and sourceType
        
    Returns:
        APIResponse with generated text
    """
    try:
        logger.info(f"Generate request - Category: {request.category}, Message: {request.message[:50]}...")
        logger.info(f"Source Type: {request.sourceType}")
        
        # Generate response using Ollama service
        response_text = ollama_service.generate_response(
            user_message=request.message,
            category=request.category,
            history=request.history,
            search_context=request.searchContext,
            source_type=request.sourceType
        )
        
        return APIResponse(
            success=True,
            data=response_text
        )
        
    except Exception as e:
        logger.error(f"Error in /api/generate: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/search")
async def search_billingparadise(request: SearchRequest):
    """
    Search and scrape BillingParadise.com for relevant content.
    
    Args:
        request: SearchRequest with query
        
    Returns:
        APIResponse with search results including primaryUrl, additionalUrls, and content
    """
    try:
        logger.info(f"Search request - Query: {request.query}")
        
        # Perform search and scraping
        results = search_service.search(request.query)
        
        return APIResponse(
            success=True,
            data=results
        )
        
    except Exception as e:
        logger.error(f"Error in /api/search: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/health")
async def health_check():
    """
    Health check endpoint to verify server and Ollama connection.
    
    Returns:
        Health status
    """
    try:
        # Test Ollama connection
        ollama_connected = ollama_service.test_connection()
        
        return {
            "status": "healthy" if ollama_connected else "degraded",
            "ollama": "connected" if ollama_connected else "disconnected"
        }
    except Exception as e:
        logger.error(f"Health check failed: {str(e)}")
        return {
            "status": "unhealthy",
            "error": str(e)
        }
