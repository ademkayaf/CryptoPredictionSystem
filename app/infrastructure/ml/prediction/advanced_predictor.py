"""Advanced predictor with caching and optimization."""

from typing import List, Optional, Any
import hashlib
import json

from app.domain.models.prediction import Prediction
from app.domain.models.trading_signal import TradingSignal
from app.domain.enums import ModelType
from app.domain.interfaces.predictor import IPredictor
from app.infrastructure.ml.prediction.ensemble_predictor import EnsemblePredictor
from app.infrastructure.ml.models.registry import model_registry
from app.infrastructure.cache.redis_client import redis_client
from app.config import settings
from app.core.logging_config import get_logger
from app.core.exceptions import PredictionException

logger = get_logger(__name__)


class AdvancedPredictor(IPredictor):
    """Advanced predictor with caching and optimization."""

    def __init__(self, use_cache: bool = True):
        """
        Initialize advanced predictor.
        
        Args:
            use_cache: Whether to use prediction caching
        """
        self.ensemble_predictor = EnsemblePredictor()
        self.use_cache = use_cache and settings.ENABLE_MODEL_CACHING

    def predict(
        self,
        symbol: str,
        features: Any,
        model_types: Optional[List[ModelType]] = None
    ) -> List[Prediction]:
        """
        Generate predictions from multiple models.
        
        Args:
            symbol: Trading symbol
            features: Input features
            model_types: Optional list of model types to use
            
        Returns:
            List of predictions from different models
        """
        logger.debug(f"Generating predictions for {symbol}")
        
        # Get active models
        if model_types:
            models = []
            for model_type in model_types:
                models.extend(model_registry.get_models_by_type(model_type))
        else:
            models = model_registry.get_active_models()
        
        if not models:
            raise PredictionException("No active models available")
        
        predictions = []
        for model in models:
            try:
                prediction = model.predict(features)
                predictions.append(prediction)
            except Exception as e:
                logger.warning(f"Model {model.model_type.value} prediction failed: {e}")
                continue
        
        return predictions

    def predict_ensemble(
        self,
        symbol: str,
        features: Any,
        method: Optional[str] = None
    ) -> TradingSignal:
        """
        Generate ensemble prediction with caching.
        
        Args:
            symbol: Trading symbol
            features: Input features
            method: Optional ensemble method (string or EnsembleMethod enum)
            
        Returns:
            Combined trading signal
        """
        """
        Generate ensemble prediction with caching.
        
        Args:
            symbol: Trading symbol
            features: Input features
            method: Optional ensemble method
            
        Returns:
            Combined trading signal
        """
        # Generate cache key
        cache_key = self._generate_cache_key(symbol, features, method)
        
        # Check cache
        if self.use_cache:
            cached_result = redis_client.get(cache_key)
            if cached_result:
                logger.debug(f"Cache hit for prediction: {cache_key}")
                return self._deserialize_signal(cached_result)
        
        # Generate prediction
        logger.debug(f"Generating ensemble prediction for {symbol}")
        from app.domain.enums import EnsembleMethod
        ensemble_method = None
        if method:
            if isinstance(method, str):
                try:
                    ensemble_method = EnsembleMethod(method)
                except ValueError:
                    ensemble_method = None
            else:
                ensemble_method = method
        signal = self.ensemble_predictor.predict_ensemble(symbol, features, method=ensemble_method)
        
        # Cache result
        if self.use_cache:
            redis_client.set(
                cache_key,
                self._serialize_signal(signal),
                ttl=settings.PREDICTION_CACHE_TTL
            )
        
        return signal

    def _generate_cache_key(self, symbol: str, features: Any, method: Optional[str]) -> str:
        """Generate cache key for prediction."""
        feature_str = json.dumps(features, sort_keys=True) if isinstance(features, dict) else str(features)
        key_data = f"{symbol}:{method}:{feature_str}"
        key_hash = hashlib.md5(key_data.encode()).hexdigest()
        return f"prediction:{key_hash}"

    def _serialize_signal(self, signal: TradingSignal) -> dict:
        """Serialize trading signal for caching."""
        return {
            "symbol": signal.symbol,
            "signal_type": signal.signal_type.value,
            "confidence": signal.confidence,
            "predicted_direction": signal.predicted_direction.value,
            "predicted_price": signal.predicted_price,
            "timestamp": signal.timestamp.isoformat() if signal.timestamp else None,
            "ensemble_method": signal.ensemble_method
        }

    def _deserialize_signal(self, data: dict) -> TradingSignal:
        """Deserialize trading signal from cache."""
        from datetime import datetime
        from app.domain.enums import SignalType, PredictionDirection
        
        return TradingSignal(
            symbol=data["symbol"],
            signal_type=SignalType(data["signal_type"]),
            confidence=data["confidence"],
            predicted_direction=PredictionDirection(data["predicted_direction"]),
            predicted_price=data.get("predicted_price"),
            timestamp=datetime.fromisoformat(data["timestamp"]) if data.get("timestamp") else None,
            ensemble_method=data.get("ensemble_method")
        )
