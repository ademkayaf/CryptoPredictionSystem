"""Ensemble predictor - combines predictions from multiple models."""

from typing import List, Optional, Dict, Any
import numpy as np

from app.domain.models.prediction import Prediction
from app.domain.models.trading_signal import TradingSignal
from app.domain.enums import ModelType, EnsembleMethod, PredictionDirection, SignalType
from app.domain.interfaces.model_strategy import IModelStrategy
from app.infrastructure.ml.models.registry import model_registry
from app.core.logging_config import get_logger
from app.core.exceptions import EnsembleException

logger = get_logger(__name__)


class EnsemblePredictor:
    """Ensemble predictor that combines multiple model predictions."""

    def __init__(self, method: EnsembleMethod = EnsembleMethod.WEIGHTED_AVERAGE):
        """
        Initialize ensemble predictor.
        
        Args:
            method: Ensemble method to use
        """
        self.method = method

    def predict_ensemble(
        self,
        symbol: str,
        features: Any,
        model_types: Optional[List[ModelType]] = None,
        method: Optional[EnsembleMethod] = None
    ) -> TradingSignal:
        """
        Generate ensemble prediction from multiple models.
        
        Args:
            symbol: Trading symbol
            features: Input features
            model_types: Optional list of model types to use
            method: Optional ensemble method (overrides default)
            
        Returns:
            Combined trading signal
            
        Raises:
            EnsembleException: If ensemble prediction fails
        """
        method = method or self.method
        
        # Get active models
        if model_types:
            models = []
            for model_type in model_types:
                models.extend(model_registry.get_models_by_type(model_type))
        else:
            models = model_registry.get_active_models()
        
        if not models:
            raise EnsembleException("No active models available for ensemble prediction")
        
        logger.info(f"Generating ensemble prediction with {len(models)} models using {method.value}")
        
        # Get predictions from all models
        predictions = []
        for model in models:
            try:
                prediction = model.predict(features)
                predictions.append(prediction)
            except Exception as e:
                logger.warning(f"Model {model.model_type.value} prediction failed: {e}")
                continue
        
        if not predictions:
            raise EnsembleException("No successful predictions from models")
        
        # Combine predictions based on method
        if method == EnsembleMethod.WEIGHTED_AVERAGE:
            return self._weighted_average(symbol, predictions)
        elif method == EnsembleMethod.VOTING:
            return self._voting(symbol, predictions)
        elif method == EnsembleMethod.ADAPTIVE:
            return self._adaptive(symbol, predictions)
        else:
            return self._weighted_average(symbol, predictions)

    def _weighted_average(
        self,
        symbol: str,
        predictions: List[Prediction]
    ) -> TradingSignal:
        """
        Combine predictions using weighted average.
        
        Args:
            symbol: Trading symbol
            predictions: List of predictions
            
        Returns:
            Combined trading signal
        """
        # Get model weights from registry
        weights = []
        values = []
        confidences = []
        
        for pred in predictions:
            try:
                metadata = model_registry.get_metadata(pred.model_type.value)
                weight = metadata.weight if metadata else 1.0
            except Exception:
                weight = 1.0
            
            weights.append(weight)
            
            # Convert direction to numeric value
            if pred.direction == PredictionDirection.UP:
                value = pred.confidence
            elif pred.direction == PredictionDirection.DOWN:
                value = -pred.confidence
            else:
                value = 0.0
            
            values.append(value)
            confidences.append(pred.confidence)
        
        # Normalize weights
        total_weight = sum(weights)
        if total_weight > 0:
            weights = [w / total_weight for w in weights]
        else:
            weights = [1.0 / len(weights)] * len(weights)
        
        # Calculate weighted average
        weighted_value = sum(v * w for v, w in zip(values, weights))
        weighted_confidence = sum(c * w for c, w in zip(confidences, weights))
        
        # Determine direction
        if weighted_value > 0.1:
            direction = PredictionDirection.UP
            signal_type = SignalType.BUY
        elif weighted_value < -0.1:
            direction = PredictionDirection.DOWN
            signal_type = SignalType.SELL
        else:
            direction = PredictionDirection.NEUTRAL
            signal_type = SignalType.HOLD
        
        # Calculate predicted price (average of non-None prices)
        prices = [p.predicted_price for p in predictions if p.predicted_price is not None]
        predicted_price = np.mean(prices) if prices else None
        
        return TradingSignal(
            symbol=symbol,
            signal_type=signal_type,
            confidence=min(abs(weighted_confidence), 1.0),
            predicted_direction=direction,
            predicted_price=predicted_price,
            contributing_predictions=predictions,
            ensemble_method=EnsembleMethod.WEIGHTED_AVERAGE.value
        )

    def _voting(
        self,
        symbol: str,
        predictions: List[Prediction]
    ) -> TradingSignal:
        """
        Combine predictions using voting.
        
        Args:
            symbol: Trading symbol
            predictions: List of predictions
            
        Returns:
            Combined trading signal
        """
        # Count votes for each direction
        votes = {
            PredictionDirection.UP: 0,
            PredictionDirection.DOWN: 0,
            PredictionDirection.NEUTRAL: 0
        }
        
        total_confidence = 0.0
        
        for pred in predictions:
            votes[pred.direction] += 1
            total_confidence += pred.confidence
        
        # Determine winning direction
        winning_direction = max(votes, key=votes.get)
        
        # Map to signal type
        if winning_direction == PredictionDirection.UP:
            signal_type = SignalType.BUY
        elif winning_direction == PredictionDirection.DOWN:
            signal_type = SignalType.SELL
        else:
            signal_type = SignalType.HOLD
        
        # Calculate average confidence
        avg_confidence = total_confidence / len(predictions) if predictions else 0.5
        
        # Calculate predicted price
        prices = [p.predicted_price for p in predictions if p.predicted_price is not None]
        predicted_price = np.mean(prices) if prices else None
        
        return TradingSignal(
            symbol=symbol,
            signal_type=signal_type,
            confidence=min(avg_confidence, 1.0),
            predicted_direction=winning_direction,
            predicted_price=predicted_price,
            contributing_predictions=predictions,
            ensemble_method=EnsembleMethod.VOTING.value
        )

    def _adaptive(
        self,
        symbol: str,
        predictions: List[Prediction]
    ) -> TradingSignal:
        """
        Combine predictions using adaptive weighting based on model performance.
        
        Args:
            symbol: Trading symbol
            predictions: List of predictions
            
        Returns:
            Combined trading signal
        """
        # Get performance-based weights
        weights = []
        values = []
        confidences = []
        
        for pred in predictions:
            try:
                metadata = model_registry.get_metadata(pred.model_type.value)
                if metadata:
                    # Use performance metrics to calculate weight
                    performance = metadata.performance_metrics.get('r2', 0.5)
                    weight = max(0.0, min(1.0, performance))  # Normalize to 0-1
                else:
                    weight = 0.5
            except Exception:
                weight = 0.5
            
            weights.append(weight)
            
            # Convert direction to numeric value
            if pred.direction == PredictionDirection.UP:
                value = pred.confidence
            elif pred.direction == PredictionDirection.DOWN:
                value = -pred.confidence
            else:
                value = 0.0
            
            values.append(value)
            confidences.append(pred.confidence)
        
        # Normalize weights
        total_weight = sum(weights)
        if total_weight > 0:
            weights = [w / total_weight for w in weights]
        else:
            weights = [1.0 / len(weights)] * len(weights)
        
        # Calculate weighted average
        weighted_value = sum(v * w for v, w in zip(values, weights))
        weighted_confidence = sum(c * w for c, w in zip(confidences, weights))
        
        # Determine direction
        if weighted_value > 0.1:
            direction = PredictionDirection.UP
            signal_type = SignalType.BUY
        elif weighted_value < -0.1:
            direction = PredictionDirection.DOWN
            signal_type = SignalType.SELL
        else:
            direction = PredictionDirection.NEUTRAL
            signal_type = SignalType.HOLD
        
        # Calculate predicted price
        prices = [p.predicted_price for p in predictions if p.predicted_price is not None]
        predicted_price = np.mean(prices) if prices else None
        
        return TradingSignal(
            symbol=symbol,
            signal_type=signal_type,
            confidence=min(abs(weighted_confidence), 1.0),
            predicted_direction=direction,
            predicted_price=predicted_price,
            contributing_predictions=predictions,
            ensemble_method=EnsembleMethod.ADAPTIVE.value
        )
