"""Signal API routes."""

from fastapi import APIRouter, Depends, HTTPException
from typing import List, Optional
from pydantic import BaseModel

from app.api.v1.dependencies import get_data_collection_service, get_db
from app.infrastructure.services.data_collection_service import DataCollectionService
from app.infrastructure.database.repositories.signal_repository import SignalRepository
from app.core.logging_config import get_logger

logger = get_logger(__name__)

router = APIRouter()


class SignalResponse(BaseModel):
    """Signal response model."""
    symbol: str
    signal_type: str
    price: float
    timestamp: str
    confidence: Optional[float] = None


@router.get("/signals", response_model=List[SignalResponse])
async def get_signals(
    symbol: Optional[str] = None,
    limit: int = 100,
    db = Depends(get_db),
    collection_service: DataCollectionService = Depends(get_data_collection_service)
):
    """Get signals."""
    try:
        repo = SignalRepository(db)
        
        if symbol:
            signals = repo.get_by_symbol(symbol, limit)
        else:
            signals = repo.get_all(limit=limit)
        
        return [
            SignalResponse(
                symbol=s.symbol,
                signal_type=s.signal_type.value,
                price=s.price,
                timestamp=s.timestamp.isoformat(),
                confidence=s.confidence
            )
            for s in signals
        ]
    except Exception as e:
        logger.error(f"Failed to get signals: {e}")
        raise HTTPException(status_code=500, detail=str(e))
