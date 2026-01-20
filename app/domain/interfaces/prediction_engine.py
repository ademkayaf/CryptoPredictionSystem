"""Prediction engine interface."""

from abc import ABC, abstractmethod
from typing import List, Optional, Any

from app.domain.models.trading_signal import TradingSignal
from app.domain.enums import ModelType


class IPredictionEngine(ABC):
    """Interface for prediction engine."""

    @abstractmethod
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
        pass
