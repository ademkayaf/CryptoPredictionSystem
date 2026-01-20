"""Trading signal domain model (combined prediction result)."""

from dataclasses import dataclass
from datetime import datetime
from typing import Optional, List

from app.domain.enums import SignalType, PredictionDirection
from app.domain.models.prediction import Prediction
from app.domain.value_objects.confidence import Confidence
from app.domain.value_objects.price import Price


@dataclass
class TradingSignal:
    """Final trading signal from ensemble predictions."""
    symbol: str
    signal_type: SignalType
    confidence: float
    predicted_direction: PredictionDirection
    predicted_price: Optional[float] = None
    timestamp: datetime = None
    contributing_predictions: Optional[List[Prediction]] = None
    ensemble_method: Optional[str] = None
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
    
    def is_actionable(self, min_confidence: float = 0.6) -> bool:
        """Check if signal is actionable (high enough confidence and not HOLD)."""
        return (
            self.confidence >= min_confidence and
            self.signal_type != SignalType.HOLD
        )
    
    def get_consensus_strength(self) -> float:
        """Get consensus strength based on contributing predictions."""
        if not self.contributing_predictions:
            return self.confidence
        
        # Average confidence of contributing predictions
        total_conf = sum(p.confidence for p in self.contributing_predictions)
        avg_conf = total_conf / len(self.contributing_predictions)
        
        # Weighted by number of predictions
        consensus = (avg_conf * 0.7) + (self.confidence * 0.3)
        return min(1.0, consensus)
    
    def should_execute(self, min_confidence: float = 0.65) -> bool:
        """Determine if signal should be executed."""
        return (
            self.is_actionable(min_confidence) and
            self.get_consensus_strength() >= min_confidence
        )
