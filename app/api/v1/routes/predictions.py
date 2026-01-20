"""Prediction API routes."""

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from typing import Optional, List

from app.api.v1.dependencies import get_create_prediction_use_case, get_prediction_history_use_case, get_db
from app.application.use_cases.predictions.create_prediction_use_case import CreatePredictionUseCase
from app.application.use_cases.predictions.get_prediction_history_use_case import GetPredictionHistoryUseCase
from app.application.dto.prediction_dto import CreatePredictionRequest, GetPredictionHistoryRequest
from app.domain.enums import ModelType
from app.core.logging_config import get_logger

logger = get_logger(__name__)

router = APIRouter()


class PredictionRequest(BaseModel):
    """Prediction request model."""
    symbol: str
    features: dict
    model_types: Optional[List[str]] = None
    use_ensemble: bool = True


class PredictionResponse(BaseModel):
    """Prediction response model."""
    symbol: str
    signal_type: str
    confidence: float
    predicted_direction: str
    predicted_price: Optional[float] = None
    ensemble_method: Optional[str] = None


@router.post("/predict", response_model=PredictionResponse)
async def predict(
    request: PredictionRequest,
    db = Depends(get_db),
    use_case: CreatePredictionUseCase = Depends(get_create_prediction_use_case)
):
    """
    Generate prediction for a symbol.
    
    Args:
        request: Prediction request
        db: Database session
        use_case: Create prediction use case
        
    Returns:
        Prediction response
    """
    try:
        model_types = None
        if request.model_types:
            model_types = [ModelType(mt) for mt in request.model_types]
        
        create_request = CreatePredictionRequest(
            symbol=request.symbol,
            features=request.features,
            model_types=model_types,
            use_ensemble=request.use_ensemble
        )
        
        response = use_case.execute(create_request)
        
        return PredictionResponse(
            symbol=response.symbol,
            signal_type=response.signal_type.value,
            confidence=response.confidence,
            predicted_direction=response.predicted_direction.value,
            predicted_price=response.predicted_price,
            ensemble_method=response.ensemble_method
        )
    except Exception as e:
        logger.error(f"Prediction failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/predictions")
async def get_predictions(
    symbol: Optional[str] = None,
    skip: int = 0,
    limit: int = 100,
    db = Depends(get_db),
    use_case: GetPredictionHistoryUseCase = Depends(get_prediction_history_use_case)
):
    """Get prediction history."""
    try:
        request = GetPredictionHistoryRequest(
            symbol=symbol,
            skip=skip,
            limit=limit
        )
        predictions = use_case.execute(request)
        
        return [
            {
                "symbol": p.symbol,
                "model_type": p.model_type.value,
                "direction": p.direction.value,
                "confidence": p.confidence,
                "predicted_price": p.predicted_price,
                "timestamp": p.timestamp.isoformat() if p.timestamp else None
            }
            for p in predictions
        ]
    except Exception as e:
        logger.error(f"Failed to get predictions: {e}")
        raise HTTPException(status_code=500, detail=str(e))
