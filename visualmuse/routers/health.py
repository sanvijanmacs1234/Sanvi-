"""Health check endpoints"""

from fastapi import APIRouter

router = APIRouter()

@router.get("/health")
async def health_check():
    """
    Health check endpoint
    """
    return {
        "status": "healthy",
        "service": "VisualMuse API",
        "version": "1.0.0"
    }

@router.get("/ready")
async def readiness_check():
    """
    Readiness check endpoint
    """
    return {
        "ready": True,
        "message": "VisualMuse is ready to serve requests"
    }
