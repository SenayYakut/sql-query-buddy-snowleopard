"""
SQL Query Buddy with SnowLeopard AI Integration
Uses SnowLeopard for text-to-SQL instead of ChromaDB RAG + GPT-4
"""
from fastapi import APIRouter
from pydantic import BaseModel
import time
from typing import List, Dict, Optional
from dotenv import load_dotenv

# Import SnowLeopard Client
from .snowleopard_client import SnowLeopardClient

load_dotenv()

router = APIRouter()

# Initialize SnowLeopard client
try:
    snowleopard_client = SnowLeopardClient()
    print("✅ SnowLeopard client initialized successfully!")
except Exception as e:
    print(f"❌ Warning: SnowLeopard client not available - {e}")
    snowleopard_client = None


# Request/Response models
class QueryRequest(BaseModel):
    question: str
    session_id: Optional[str] = "default"
    user_id: Optional[str] = "anonymous"


class QueryResponse(BaseModel):
    sql: str
    results: List[Dict]
    insights: str
    explanation: str
    optimization: str
    execution_time_ms: float
    powered_by: str = "SnowLeopard AI"


# Main endpoint with SnowLeopard
@router.post("/query", response_model=QueryResponse)
def query_with_snowleopard(req: QueryRequest):
    """
    Enhanced endpoint using SnowLeopard AI for text-to-SQL.
    No RAG pipeline needed - SnowLeopard handles schema understanding!
    """
    try:
        if not snowleopard_client:
            raise Exception("SnowLeopard client not initialized. Check your API key and datafile ID.")

        start_time = time.time()

        # Use SnowLeopard's retrieve endpoint
        # Note: For demo purposes, we're using 'retrieve' which returns SQL + data
        # You could also use 'response' endpoint for natural language responses
        snowleopard_response = snowleopard_client.retrieve(
            user_query=req.question,
            context=None  # Can add memory context here if needed
        )

        # Extract SQL and data from SnowLeopard response
        # SnowLeopard returns {data: [{query: "", rows: [...]}]}
        raw_data = snowleopard_response.get("data", [])

        sql_query = ""
        results = []

        if raw_data and len(raw_data) > 0:
            first_result = raw_data[0]
            sql_query = first_result.get("query", "")
            rows = first_result.get("rows", [])
            results = rows if isinstance(rows, list) else []

        execution_time = (time.time() - start_time) * 1000

        # Generate insights, explanations using SnowLeopard's response endpoint
        # For now, using simple placeholders - you can enhance this
        explanation = f"SnowLeopard generated this SQL query to answer your question. The query retrieves {len(results)} rows from the database."

        if len(results) == 0:
            insights = "No results found for your query."
        else:
            insights = f"Found {len(results)} result(s). SnowLeopard analyzed your natural language question and generated the appropriate SQL query automatically - no schema embedding or RAG pipeline needed!"

        optimization = "SnowLeopard provides ~95% accuracy out of the box with no tuning required!"

        return QueryResponse(
            sql=sql_query,
            results=results,
            insights=insights,
            explanation=explanation,
            optimization=optimization,
            execution_time_ms=execution_time,
            powered_by="SnowLeopard AI"
        )

    except Exception as e:
        import traceback
        print(f"Error: {e}")
        print(traceback.format_exc())

        return QueryResponse(
            sql="Error",
            results=[{"error": str(e)}],
            insights=f"SnowLeopard API error: {str(e)}",
            explanation="Please check your SnowLeopard API key and datafile ID.",
            optimization="N/A",
            execution_time_ms=0.0,
            powered_by="SnowLeopard AI"
        )


@router.get("/health")
def health_check():
    """Check if SnowLeopard client is initialized"""
    return {
        "status": "healthy" if snowleopard_client else "not initialized",
        "powered_by": "SnowLeopard AI",
        "message": "No RAG pipeline needed! SnowLeopard handles everything."
    }
