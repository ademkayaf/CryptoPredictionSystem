"""Prediction DTOs."""

from dataclasses import dataclass
from typing import Optional, List, Dict, Any
from datetime import datetime

from app.domain.enums import ModelType, SignalType, PredictionDirection


@dataclass
class CreatePredictionRequest:
    """Request for creating a prediction."""
    symbol: str
    features: Dict[str, Any]
    model_types: Optional[List[ModelType]] = None
    use_ensemble: bool = True


@dataclass
class PredictionResponse:
    """Response for prediction."""
    symbol: str
    signal_type: SignalType
    confidence: float
    predicted_direction: PredictionDirection
    predicted_price: Optional[float] = None
    timestamp: datetime = None
    ensemble_method: Optional[str] = None
    contributing_predictions: Optional[List] = None

    def __post_init__(self):
        """Initialize timestamp if not provided."""
        if self.timestamp is None:
            self.timestamp = datetime.utcnow()


@dataclass
class GetPredictionHistoryRequest:
    """Request for getting prediction history."""
    symbol: Optional[str] = None
    skip: int = 0
    limit: int = 100
