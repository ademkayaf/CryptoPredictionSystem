"""Predictor interface - contract for prediction engines."""

from abc import ABC, abstractmethod
from typing import List, Optional, Any

from app.domain.models.prediction import Prediction
from app.domain.models.trading_signal import TradingSignal
from app.domain.enums import ModelType


class IPredictor(ABC):
    """Interface for prediction engines."""

    @abstractmethod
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
        pass

    @abstractmethod
    def predict_ensemble(
        self,
        symbol: str,
        features: Any,
        method: Optional[str] = None
    ) -> TradingSignal:
        """
        Generate ensemble prediction.
        
        Args:
            symbol: Trading symbol
            features: Input features
            method: Ensemble method to use
            
        Returns:
            Combined trading signal
        """
        pass
