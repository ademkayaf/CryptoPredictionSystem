"""Adaptive behavior service interface."""

from abc import ABC, abstractmethod
from typing import Dict, List, Optional


class IAdaptiveBehaviorService(ABC):
    """Interface for adaptive behavior service."""

    @abstractmethod
    def update_model_weights(self) -> Dict[str, float]:
        """
        Update model weights based on recent performance.
        
        Returns:
            Dictionary of updated model weights
        """
        pass

    @abstractmethod
    def disable_low_performing_models(self, threshold: Optional[float] = None) -> List[str]:
        """
        Disable models with performance below threshold.
        
        Args:
            threshold: Performance threshold
            
        Returns:
            List of disabled model IDs
        """
        pass
