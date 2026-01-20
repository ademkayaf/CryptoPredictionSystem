"""LightGBM model strategy implementation."""

from typing import Any, Dict, Optional
import lightgbm as lgb
import numpy as np
import pickle
from pathlib import Path

from app.infrastructure.ml.models.base_model import BaseModelStrategy
from app.domain.enums import ModelType
from app.core.logging_config import get_logger

logger = get_logger(__name__)


class LightGBMStrategy(BaseModelStrategy):
    """LightGBM gradient boosting model strategy."""

    @property
    def model_type(self) -> ModelType:
        """Return the model type."""
        return ModelType.LIGHTGBM

    def get_default_hyperparameters(self) -> Dict[str, Any]:
        """Get default LightGBM hyperparameters."""
        return {
            "n_estimators": 100,
            "max_depth": 6,
            "learning_rate": 0.1,
            "subsample": 0.8,
            "colsample_bytree": 0.8,
            "random_state": 42,
            "objective": "regression",
            "metric": "rmse",
            "verbosity": -1
        }

    def _train_impl(
        self,
        X_train: Any,
        y_train: Any,
        X_val: Optional[Any] = None,
        y_val: Optional[Any] = None,
        hyperparameters: Optional[Dict[str, Any]] = None
    ) -> Dict[str, float]:
        """Train LightGBM model."""
        if hyperparameters is None:
            hyperparameters = self.get_default_hyperparameters()
        
        logger.info(f"Training LightGBM model with hyperparameters: {hyperparameters}")
        
        # Create and train model
        self.model = lgb.LGBMRegressor(**hyperparameters)
        
        # Prepare validation set if provided
        eval_set = None
        if X_val is not None and y_val is not None:
            eval_set = [(X_val, y_val)]
        
        self.model.fit(
            X_train,
            y_train,
            eval_set=eval_set,
            verbose=False
        )
        
        # Calculate metrics
        train_score = self.model.score(X_train, y_train)
        metrics = {"train_score": float(train_score)}
        
        if X_val is not None and y_val is not None:
            val_score = self.model.score(X_val, y_val)
            metrics["val_score"] = float(val_score)
        
        logger.info(f"LightGBM training completed. Metrics: {metrics}")
        return metrics

    def _predict_impl(self, features: Any) -> Dict[str, Any]:
        """Make prediction with LightGBM model."""
        if isinstance(features, dict):
            feature_array = np.array([list(features.values())])
        else:
            feature_array = np.array(features).reshape(1, -1)
        
        prediction = self.model.predict(feature_array)[0]
        
        # Calculate confidence
        confidence = min(abs(prediction) / 10.0, 1.0) if prediction != 0 else 0.5
        
        return {
            "price": float(prediction),
            "change": float(prediction),
            "confidence": confidence
        }

    def _evaluate_impl(self, X_test: Any, y_test: Any) -> Dict[str, float]:
        """Evaluate LightGBM model."""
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
        """Save LightGBM model."""
        with open(path, 'wb') as f:
            pickle.dump(self.model, f)
        logger.debug(f"LightGBM model saved to {path}")

    def _load_impl(self, path: str) -> None:
        """Load LightGBM model."""
        with open(path, 'rb') as f:
            self.model = pickle.load(f)
        logger.debug(f"LightGBM model loaded from {path}")
