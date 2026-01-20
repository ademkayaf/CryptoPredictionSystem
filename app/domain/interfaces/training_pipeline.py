"""Training pipeline interface."""

from abc import ABC, abstractmethod
from typing import List, Optional, Dict, Any

from app.domain.models.model_metadata import ModelMetadata
from app.domain.enums import ModelType


class ITrainingPipeline(ABC):
    """Interface for training pipeline."""

    @abstractmethod
    def run(
        self,
        X_train: Any,
        y_train: Any,
        X_val: Optional[Any] = None,
        y_val: Optional[Any] = None,
        hyperparameters: Optional[Dict[ModelType, Dict[str, Any]]] = None
    ) -> List[ModelMetadata]:
        """
        Run training pipeline.
        
        Args:
            X_train: Training features
            y_train: Training targets
            X_val: Validation features (optional)
            y_val: Validation targets (optional)
            hyperparameters: Optional hyperparameters per model type
            
        Returns:
            List of trained model metadata
        """
        pass
