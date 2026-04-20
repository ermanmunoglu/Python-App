"""
FastAPI Web Search Backend
A free, open-source web search API using DuckDuckGo
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
from ddgs import DDGS
from datetime import datetime
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="Web Search API",
    description="A free web search API powered by DuckDuckGo - No data storage, no AI tools",
    version="1.0.0",
    docs_url="/api/docs",
    openapi_url="/api/openapi.json"
)

# Add CORS middleware for frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins (safe for local development)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic models for API
class SearchRequest(BaseModel):
    """Request model for search endpoint"""
    query: str
    max_results: int = 10

class SearchResult(BaseModel):
    """Individual search result"""
    title: str
    url: str
    snippet: str
    domain: str

class SearchResponse(BaseModel):
    """Response model for search results"""
    query: str
    results: List[SearchResult]
    count: int
    timestamp: str

class HealthResponse(BaseModel):
    """Health check response"""
    status: str
    message: str

# Routes
@app.get("/api/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint"""
    logger.info("Health check requested")
    return HealthResponse(
        status="healthy",
        message="Web Search API is running"
    )

@app.post("/api/search", response_model=SearchResponse)
async def search(request: SearchRequest):
    """
    Search the web using DuckDuckGo
    
    - **query**: Search query string
    - **max_results**: Maximum number of results to return (default: 10, max: 50)
    
    Returns search results with title, URL, snippet, and domain
    """
    query = request.query.strip()
    
    # Validation
    if not query:
        logger.warning("Empty search query received")
        raise HTTPException(status_code=400, detail="Search query cannot be empty")
    
    if len(query) > 500:
        logger.warning(f"Query too long: {len(query)} characters")
        raise HTTPException(status_code=400, detail="Query must be less than 500 characters")
    
    if request.max_results < 1 or request.max_results > 50:
        logger.warning(f"Invalid max_results: {request.max_results}")
        raise HTTPException(status_code=400, detail="max_results must be between 1 and 50")
    
    try:
        logger.info(f"Searching for: {query}")
        
        # Perform search using DuckDuckGo
        ddgs = DDGS()
        raw_results = ddgs.text(query, max_results=request.max_results)
        
        # Format results
        formatted_results = []
        for result in raw_results:
            try:
                # Extract domain from URL
                from urllib.parse import urlparse
                domain = urlparse(result['href']).netloc.replace('www.', '')
                
                formatted_results.append(SearchResult(
                    title=result['title'],
                    url=result['href'],
                    snippet=result['body'][:300],  # Limit snippet length
                    domain=domain
                ))
            except Exception as e:
                logger.warning(f"Error formatting result: {e}")
                continue
        
        logger.info(f"Found {len(formatted_results)} results for: {query}")
        
        return SearchResponse(
            query=query,
            results=formatted_results,
            count=len(formatted_results),
            timestamp=datetime.now().isoformat()
        )
    
    except Exception as e:
        logger.error(f"Search error: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Search failed: {str(e)}"
        )

@app.get("/api/")
async def root():
    """Root endpoint with API information"""
    return {
        "name": "Web Search API",
        "version": "1.0.0",
        "description": "A free web search API powered by DuckDuckGo",
        "endpoints": {
            "health": "/api/health",
            "search": "/api/search (POST)",
            "documentation": "/api/docs"
        },
        "note": "No data is stored. Results are only retrieved in real-time from DuckDuckGo"
    }

# Root redirect
@app.get("/")
async def redirect_to_docs():
    """Redirect to API documentation"""
    return {
        "message": "Welcome to Web Search API",
        "docs": "/api/docs",
        "frontend": "/"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
