"""
FastAPI Backend for Calculator Application
Handles calculation history storage and retrieval
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
import uuid

# Initialize FastAPI app
app = FastAPI(
    title="Calculator API",
    description="Backend service for calculator application",
    version="1.0.0"
)

# Enable CORS for frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify actual origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Pydantic models for request/response validation
class CalculationEntry(BaseModel):
    expression: str
    result: float
    timestamp: str


class CalculationResponse(BaseModel):
    success: bool
    message: str
    data: Optional[CalculationEntry] = None


class HealthResponse(BaseModel):
    status: str
    timestamp: str


# In-memory storage for calculations (resets on server restart)
calculation_history: List[CalculationEntry] = []


@app.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint"""
    return HealthResponse(
        status="healthy",
        timestamp=datetime.utcnow().isoformat()
    )


@app.post("/api/calculations", response_model=CalculationResponse)
async def save_calculation(entry: CalculationEntry):
    """
    Save a calculation to history

    Args:
        entry: Calculation entry containing expression, result, and timestamp

    Returns:
        CalculationResponse confirming the save operation
    """
    try:
        # Validate the calculation entry
        if not entry.expression:
            raise HTTPException(status_code=400, detail="Expression cannot be empty")

        if not isinstance(entry.result, (int, float)):
            raise HTTPException(status_code=400, detail="Result must be a number")

        # Add to in-memory history
        calculation_history.append(entry)

        return CalculationResponse(
            success=True,
            message="Calculation saved successfully",
            data=entry
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to save calculation: {str(e)}")


@app.get("/api/calculations", response_model=List[CalculationEntry])
async def get_calculations(limit: int = 50):
    """
    Retrieve calculation history

    Args:
        limit: Maximum number of entries to return (default: 50)

    Returns:
        List of calculation entries, most recent first
    """
    return list(reversed(calculation_history[-limit:]))


@app.delete("/api/calculations")
async def clear_calculations():
    """
    Clear all calculation history

    Returns:
        Confirmation message
    """
    global calculation_history
    calculation_history = []
    return {"success": True, "message": "History cleared successfully"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)