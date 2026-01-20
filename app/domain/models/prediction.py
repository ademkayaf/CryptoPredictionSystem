"""Prediction domain model."""

from dataclasses import dataclass
from datetime import datetime
from typing import Optional

from app.domain.enums import PredictionDirection, ModelType
from app.domain.value_objects.confidence import Confidence
from app.domain.value_objects.price import Price


@dataclass
class Prediction:
    """Model prediction domain model."""
    symbol: str
    model_type: ModelType
    direction: PredictionDirection
    confidence: float
    predicted_price: Optional[float] = None
    timestamp: datetime = None
    model_version: Optional[str] = None
    metadata: Optional[dict] = None

    def __post_init__(self):
        """Initialize timestamp if not provided."""
        if self.timestamp is None:
            self.timestamp = datetime.utcnow()
        
        if not (0.0 <= self.confidence <= 1.0):
            raise ValueError("Confidence must be between 0.0 and 1.0")
    
    def get_confidence_vo(self) -> Confidence:
        """Get confidence as value object."""
        return Confidence(self.confidence)
    
    def get_predicted_price_vo(self) -> Optional[Price]:
        """Get predicted price as value object."""
        if self.predicted_price is None:
            return None
        return Price(self.predicted_price)
    
    def is_high_confidence(self, threshold: float = 0.7) -> bool:
        """Check if prediction has high confidence."""
        return self.get_confidence_vo().is_high(threshold)
    
    def is_reliable(self) -> bool:
        """Check if prediction is reliable (high confidence and valid direction)."""
        return self.is_high_confidence() and self.direction != PredictionDirection.HOLD
    
    def get_risk_level(self) -> str:
        """Get risk level based on confidence."""
        conf = self.get_confidence_vo()
        if conf.is_high():
            return "low"
        elif conf.is_low():
            return "high"
        else:
            return "medium"
