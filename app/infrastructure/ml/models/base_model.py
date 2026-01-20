"""Base model strategy implementation."""

from abc import ABC, abstractmethod
from typing import Any, Dict, Optional
from pathlib import Path
from datetime import datetime
import hashlib
import json

from app.domain.interfaces.model_strategy import IModelStrategy
from app.domain.models.model_metadata import ModelMetadata
from app.domain.models.prediction import Prediction
from app.domain.enums import ModelType, ModelStatus, PredictionDirection
from app.core.logging_config import get_logger

logger = get_logger(__name__)


class BaseModelStrategy(IModelStrategy, ABC):
    """Base class for all ML model strategies."""

    def __init__(self):
        """Initialize base model strategy."""
        self.model = None
        self.model_metadata: Optional[ModelMetadata] = None

    @property
    @abstractmethod
    def model_type(self) -> ModelType:
        """Return the model type."""
        pass

    def train(
        self,
        X_train: Any,
        y_train: Any,
        X_val: Optional[Any] = None,
        y_val: Optional[Any] = None,
        hyperparameters: Optional[Dict[str, Any]] = None
    ) -> ModelMetadata:
        """
        Train the model (calls abstract _train_impl).
        
        Args:
            X_train: Training features
            y_train: Training targets
            X_val: Validation features (optional)
            y_val: Validation targets (optional)
            hyperparameters: Model hyperparameters
            
        Returns:
            ModelMetadata with training results
        """
        logger.info(f"Starting training for {self.model_type.value} model")
        
        # Default hyperparameters
        if hyperparameters is None:
            hyperparameters = self.get_default_hyperparameters()
        
        # Train the model
        metrics = self._train_impl(X_train, y_train, X_val, y_val, hyperparameters)
        
        # Create model metadata
        model_id = self._generate_model_id()
        version = self._generate_version()
        
        self.model_metadata = ModelMetadata(
            model_id=model_id,
            model_type=self.model_type,
            version=version,
            status=ModelStatus.ACTIVE,
            created_at=datetime.utcnow(),
            performance_metrics=metrics,
            hyperparameters=hyperparameters,
            training_data_hash=self._hash_training_data(X_train, y_train),
            is_active=True,
            weight=1.0
        )
        
        logger.info(f"Training completed for {self.model_type.value} model: {model_id}")
        return self.model_metadata

    @abstractmethod
    def _train_impl(
        self,
        X_train: Any,
        y_train: Any,
        X_val: Optional[Any] = None,
        y_val: Optional[Any] = None,
        hyperparameters: Optional[Dict[str, Any]] = None
    ) -> Dict[str, float]:
        """
        Internal training implementation.
        
        Returns:
            Dictionary of performance metrics
        """
        pass

    def predict(self, features: Any) -> Prediction:
        """
        Make a prediction.
        
        Args:
            features: Input features for prediction
            
        Returns:
            Prediction object
        """
        if self.model is None:
            raise ValueError("Model not loaded. Call load() first.")
        
        logger.debug(f"Making prediction with {self.model_type.value} model")
        
        # Get prediction from model
        prediction_result = self._predict_impl(features)
        
        # Convert to Prediction domain model
        direction = self._determine_direction(prediction_result)
        confidence = self._calculate_confidence(prediction_result)
        
        return Prediction(
            symbol=features.get('symbol', 'UNKNOWN') if isinstance(features, dict) else 'UNKNOWN',
            model_type=self.model_type,
            direction=direction,
            confidence=confidence,
            predicted_price=prediction_result.get('price') if isinstance(prediction_result, dict) else None,
            model_version=self.model_metadata.version if self.model_metadata else None
        )

    @abstractmethod
    def _predict_impl(self, features: Any) -> Dict[str, Any]:
        """
        Internal prediction implementation.
        
        Returns:
            Dictionary with prediction results
        """
        pass

    def evaluate(self, X_test: Any, y_test: Any) -> Dict[str, float]:
        """
        Evaluate model performance.
        
        Args:
            X_test: Test features
            y_test: Test targets
            
        Returns:
            Dictionary of performance metrics
        """
        if self.model is None:
            raise ValueError("Model not loaded. Call load() first.")
        
        logger.info(f"Evaluating {self.model_type.value} model")
        return self._evaluate_impl(X_test, y_test)

    @abstractmethod
    def _evaluate_impl(self, X_test: Any, y_test: Any) -> Dict[str, float]:
        """
        Internal evaluation implementation.
        
        Returns:
            Dictionary of performance metrics
        """
        pass

    def save(self, path: str) -> None:
        """
        Save the model to disk.
        
        Args:
            path: Path to save the model
        """
        if self.model is None:
            raise ValueError("No model to save. Train or load a model first.")
        
        save_path = Path(path)
        save_path.parent.mkdir(parents=True, exist_ok=True)
        
        logger.info(f"Saving {self.model_type.value} model to {path}")
        self._save_impl(path)
        
        # Update metadata file path
        if self.model_metadata:
            self.model_metadata.file_path = str(save_path.absolute())

    @abstractmethod
    def _save_impl(self, path: str) -> None:
        """Internal save implementation."""
        pass

    def load(self, path: str) -> None:
        """
        Load the model from disk.
        
        Args:
            path: Path to load the model from
        """
        if not Path(path).exists():
            raise FileNotFoundError(f"Model file not found: {path}")
        
        logger.info(f"Loading {self.model_type.value} model from {path}")
        self._load_impl(path)

    @abstractmethod
    def _load_impl(self, path: str) -> None:
        """Internal load implementation."""
        pass

    def get_model_info(self) -> Dict[str, Any]:
        """
        Get model information.
        
        Returns:
            Dictionary with model information
        """
        info = {
            "model_type": self.model_type.value,
            "is_trained": self.model is not None,
        }
        
        if self.model_metadata:
            info.update({
                "model_id": self.model_metadata.model_id,
                "version": self.model_metadata.version,
                "status": self.model_metadata.status.value,
                "performance_metrics": self.model_metadata.performance_metrics,
                "hyperparameters": self.model_metadata.hyperparameters,
                "is_active": self.model_metadata.is_active,
                "weight": self.model_metadata.weight,
            })
        
        return info

    def get_default_hyperparameters(self) -> Dict[str, Any]:
        """
        Get default hyperparameters for the model.
        
        Returns:
            Dictionary of default hyperparameters
        """
        return {}

    def _generate_model_id(self) -> str:
        """Generate unique model ID."""
        timestamp = datetime.utcnow().isoformat()
        return f"{self.model_type.value}_{int(datetime.utcnow().timestamp())}"

    def _generate_version(self) -> str:
        """Generate model version."""
        return datetime.utcnow().strftime("%Y%m%d_%H%M%S")

    def _hash_training_data(self, X_train: Any, y_train: Any) -> str:
        """Generate hash of training data."""
        try:
            data_str = json.dumps({"X": str(X_train), "y": str(y_train)}, sort_keys=True)
            return hashlib.sha256(data_str.encode()).hexdigest()[:16]
        except Exception:
            return "unknown"

    def _determine_direction(self, prediction_result: Dict[str, Any]) -> PredictionDirection:
        """Determine prediction direction from result."""
        if isinstance(prediction_result, dict):
            change = prediction_result.get('change', 0)
            if change > 0.01:
                return PredictionDirection.UP
            elif change < -0.01:
                return PredictionDirection.DOWN
        return PredictionDirection.NEUTRAL

    def _calculate_confidence(self, prediction_result: Dict[str, Any]) -> float:
        """Calculate confidence score from prediction result."""
        if isinstance(prediction_result, dict):
            return float(prediction_result.get('confidence', 0.5))
        return 0.5
