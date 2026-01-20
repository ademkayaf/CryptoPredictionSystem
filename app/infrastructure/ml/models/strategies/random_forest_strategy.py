"""Random Forest model strategy implementation."""

from typing import Any, Dict, Optional
from sklearn.ensemble import RandomForestRegressor
import numpy as np
import pickle
from pathlib import Path

from app.infrastructure.ml.models.base_model import BaseModelStrategy
from app.domain.enums import ModelType
from app.core.logging_config import get_logger

logger = get_logger(__name__)


class RandomForestStrategy(BaseModelStrategy):
    """Random Forest model strategy."""

    @property
    def model_type(self) -> ModelType:
        """Return the model type."""
        return ModelType.RANDOM_FOREST

    def get_default_hyperparameters(self) -> Dict[str, Any]:
        """Get default Random Forest hyperparameters."""
        return {
            "n_estimators": 100,
            "max_depth": 10,
            "min_samples_split": 2,
            "min_samples_leaf": 1,
            "random_state": 42,
            "n_jobs": -1
        }

    def _train_impl(
        self,
        X_train: Any,
        y_train: Any,
        X_val: Optional[Any] = None,
        y_val: Optional[Any] = None,
        hyperparameters: Optional[Dict[str, Any]] = None
    ) -> Dict[str, float]:
        """Train Random Forest model."""
        if hyperparameters is None:
            hyperparameters = self.get_default_hyperparameters()
        
        logger.info(f"Training Random Forest model with hyperparameters: {hyperparameters}")
        
        # Create and train model
        self.model = RandomForestRegressor(**hyperparameters)
        self.model.fit(X_train, y_train)
        
        # Calculate metrics
        train_score = self.model.score(X_train, y_train)
        metrics = {"train_score": float(train_score)}
        
        if X_val is not None and y_val is not None:
            val_score = self.model.score(X_val, y_val)
            metrics["val_score"] = float(val_score)
        
        logger.info(f"Random Forest training completed. Metrics: {metrics}")
        return metrics

    def _predict_impl(self, features: Any) -> Dict[str, Any]:
        """Make prediction with Random Forest model."""
        if isinstance(features, dict):
            feature_array = np.array([list(features.values())])
        else:
            feature_array = np.array(features).reshape(1, -1)
        
        prediction = self.model.predict(feature_array)[0]
        
        # Calculate confidence based on prediction variance
        predictions = self.model.estimators_[0].predict(feature_array)
        variance = np.var(predictions)
        confidence = max(0.0, 1.0 - min(variance / 10.0, 1.0))
        
        return {
            "price": float(prediction),
            "change": float(prediction),
            "confidence": confidence
        }

    def _evaluate_impl(self, X_test: Any, y_test: Any) -> Dict[str, float]:
        """Evaluate Random Forest model."""
        predictions = self.model.predict(X_test)
        
        # Calculate metrics
        mse = np.mean((predictions - y_test) ** 2)
        mae = np.mean(np.abs(predictions - y_test))
        rmse = np.sqrt(mse)
        r2 = self.model.score(X_test, y_test)
        
        return {
            "mse": float(mse),
            "mae": float(mae),
            "rmse": float(rmse),
            "r2": float(r2)
        }

    def _save_impl(self, path: str) -> None:
        """Save Random Forest model."""
        with open(path, 'wb') as f:
            pickle.dump(self.model, f)
        logger.debug(f"Random Forest model saved to {path}")

    def _load_impl(self, path: str) -> None:
        """Load Random Forest model."""
        with open(path, 'rb') as f:
            self.model = pickle.load(f)
        logger.debug(f"Random Forest model loaded from {path}")
