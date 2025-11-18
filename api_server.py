"""
FastAPI Backend Service
Provides REST API endpoints for database queries
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List
import uvicorn
from sql_agent import get_agent
from config import settings


# Create FastAPI application
app = FastAPI(
    title="SQL Chatbot API",
    description="LangChain-based database query chatbot API with complex JOIN support",
    version="1.0.0"
)

# Add CORS middleware for cross-origin access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, should limit to specific domains
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Request models
class ChatRequest(BaseModel):
    """Chat request model"""
    question: str
    
    class Config:
        schema_extra = {
            "example": {
                "question": "What tables are in the database?"
            }
        }


class SQLRequest(BaseModel):
    """SQL execution request model"""
    sql: str
    
    class Config:
        schema_extra = {
            "example": {
                "sql": "SELECT TOP 10 * FROM Employees"
            }
        }


# Response models
class ChatResponse(BaseModel):
    """Chat response model"""
    question: str
    answer: str
    success: bool


class TableListResponse(BaseModel):
    """Table list response model"""
    tables: List[str]
    count: int


class TableInfoResponse(BaseModel):
    """Table info response model"""
    info: str


class HealthResponse(BaseModel):
    """Health check response"""
    status: str
    message: str


# API endpoints
@app.get("/", response_model=dict)
async def root():
    """Root path"""
    return {
        "message": "SQL Chatbot API",
        "version": "1.0.0",
        "docs": "/docs"
    }


@app.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint"""
    try:
        agent = get_agent()
        if agent.db is not None:
            return HealthResponse(
                status="healthy",
                message="Database connection is healthy"
            )
        else:
            return HealthResponse(
                status="unhealthy",
                message="Database not connected"
            )
    except Exception as e:
        return HealthResponse(
            status="unhealthy",
            message=f"Error: {str(e)}"
        )


@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    Chat endpoint - Query database using natural language
    
    Args:
        request: Request containing user's question
        
    Returns:
        Query results
    """
    try:
        if not request.question or not request.question.strip():
            raise HTTPException(status_code=400, detail="Question cannot be empty")
        
        agent = get_agent()
        answer = agent.ask_db(request.question)
        
        return ChatResponse(
            question=request.question,
            answer=answer,
            success=True
        )
        
    except Exception as e:
        return ChatResponse(
            question=request.question,
            answer=f"Processing error: {str(e)}",
            success=False
        )


@app.post("/chat/steps", response_model=dict)
async def chat_with_steps(request: ChatRequest):
    """
    Chat endpoint with detailed thinking steps
    
    Args:
        request: Request containing user's question
        
    Returns:
        Query results with intermediate thinking steps
    """
    try:
        if not request.question or not request.question.strip():
            raise HTTPException(status_code=400, detail="Question cannot be empty")
        
        agent = get_agent()
        result = agent.ask_db_with_steps(request.question)
        
        return result
        
    except Exception as e:
        return {
            "success": False,
            "error": f"Processing error: {str(e)}",
            "question": request.question,
            "steps": []
        }


@app.get("/tables", response_model=TableListResponse)
async def list_tables():
    """
    Get all table names
    
    Returns:
        List of all tables in the database
    """
    try:
        agent = get_agent()
        tables = agent.list_tables()
        
        return TableListResponse(
            tables=tables,
            count=len(tables)
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get table list: {str(e)}")


@app.get("/tables/info", response_model=TableInfoResponse)
async def get_table_info():
    """
    Get detailed database table information
    
    Returns:
        Table structure information
    """
    try:
        agent = get_agent()
        info = agent.get_table_info()
        
        return TableInfoResponse(info=info)
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get table info: {str(e)}")


@app.get("/tables/relationships", response_model=TableInfoResponse)
async def get_table_relationships():
    """
    Get database table relationship documentation
    
    Returns:
        Table relationship documentation
    """
    try:
        agent = get_agent()
        info = agent.get_relationships_info()
        
        return TableInfoResponse(info=info)
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get table relationships: {str(e)}")


@app.post("/sql/execute", response_model=dict)
async def execute_sql(request: SQLRequest):
    """
    Execute SQL query directly (use with caution)
    
    Args:
        request: Request containing SQL statement
        
    Returns:
        Query results
    """
    try:
        if not request.sql or not request.sql.strip():
            raise HTTPException(status_code=400, detail="SQL statement cannot be empty")
        
        # Security check: Only allow SELECT statements
        sql_upper = request.sql.strip().upper()
        if not sql_upper.startswith("SELECT"):
            raise HTTPException(
                status_code=403,
                detail="Only SELECT queries are allowed"
            )
        
        agent = get_agent()
        result = agent.execute_sql(request.sql)
        
        return result
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to execute SQL: {str(e)}")


# Startup function
def start_server():
    """Start API server"""
    print(f"Starting API server...")
    print(f"Access URL: http://{settings.api_host}:{settings.api_port}")
    print(f"API Documentation: http://localhost:{settings.api_port}/docs")
    
    uvicorn.run(
        app,
        host=settings.api_host,
        port=settings.api_port,
        log_level="info"
    )


if __name__ == "__main__":
    start_server()

