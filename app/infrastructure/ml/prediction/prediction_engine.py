"""Prediction engine - main prediction orchestration."""

from typing import List, Optional, Any
from datetime import datetime

from app.domain.models.prediction import Prediction
from app.domain.models.trading_signal import TradingSignal
from app.domain.enums import ModelType
from app.domain.interfaces.prediction_engine import IPredictionEngine
from app.infrastructure.ml.prediction.advanced_predictor import AdvancedPredictor
from app.core.logging_config import get_logger

logger = get_logger(__name__)


class PredictionEngine(IPredictionEngine):
    """Main prediction engine for orchestrating predictions."""

    def __init__(self):
        """Initialize prediction engine."""
        self.predictor = AdvancedPredictor()

    def predict(
        self,
        symbol: str,
        features: Any,
        model_types: Optional[List[ModelType]] = None,
        use_ensemble: bool = True
    ) -> TradingSignal:
        """
        Generate prediction for a symbol.
        
        Args:
            symbol: Trading symbol
            features: Input features
            model_types: Optional list of model types to use
            use_ensemble: Whether to use ensemble prediction
            
        Returns:
            Trading signal
        """
        logger.info(f"Generating prediction for {symbol}")
        
        if use_ensemble:
            return self.predictor.predict_ensemble(symbol, features)
        else:
            # Get individual predictions
            predictions = self.predictor.predict(symbol, features, model_types)
            
            # Convert to trading signal (use first prediction)
            if predictions:
                pred = predictions[0]
                from app.domain.enums import SignalType
                
                if pred.direction.value == "up":
                    signal_type = SignalType.BUY
                elif pred.direction.value == "down":
                    signal_type = SignalType.SELL
                else:
                    signal_type = SignalType.HOLD
                
                return TradingSignal(
                    symbol=symbol,
                    signal_type=signal_type,
                    confidence=pred.confidence,
                    predicted_direction=pred.direction,
                    predicted_price=pred.predicted_price,
                    contributing_predictions=[pred]
                )
            else:
                raise ValueError("No predictions generated")
