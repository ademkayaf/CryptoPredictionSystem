"""Model strategy interface - contract for all ML model implementations."""

from abc import ABC, abstractmethod
from typing import Any, Dict, Optional

from app.domain.models.model_metadata import ModelMetadata
from app.domain.models.prediction import Prediction
from app.domain.enums import ModelType


class IModelStrategy(ABC):
    """Interface for ML model strategies."""

    @property
    @abstractmethod
    def model_type(self) -> ModelType:
        """Return the model type."""
        pass

    @abstractmethod
    def train(
        self,
        X_train: Any,
        y_train: Any,
        X_val: Optional[Any] = None,
        y_val: Optional[Any] = None,
        hyperparameters: Optional[Dict[str, Any]] = None
    ) -> ModelMetadata:
        """
        Train the model.
        
        Args:
            X_train: Training features
            y_train: Training targets
            X_val: Validation features (optional)
            y_val: Validation targets (optional)
            hyperparameters: Model hyperparameters
            
        Returns:
            ModelMetadata with training results
        """
        pass

    @abstractmethod
    def predict(self, features: Any) -> Prediction:
        """
        Make a prediction.
        
        Args:
            features: Input features for prediction
            
        Returns:
            Prediction object
        """
        pass

    @abstractmethod
    def evaluate(self, X_test: Any, y_test: Any) -> Dict[str, float]:
        """
        Evaluate model performance.
        
        Args:
            X_test: Test features
            y_test: Test targets
            
        Returns:
            Dictionary of performance metrics
        """
        pass

    @abstractmethod
    def save(self, path: str) -> None:
        """
        Save the model to disk.
        
        Args:
            path: Path to save the model
        """
        pass

    @abstractmethod
    def load(self, path: str) -> None:
        """
        Load the model from disk.
        
        Args:
            path: Path to load the model from
        """
        pass

    @abstractmethod
    def get_model_info(self) -> Dict[str, Any]:
        """
        Get model information.
        
        Returns:
            Dictionary with model information
        """
        pass
