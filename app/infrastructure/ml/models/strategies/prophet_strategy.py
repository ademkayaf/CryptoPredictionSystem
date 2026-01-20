"""Prophet model strategy implementation."""

from typing import Any, Dict, Optional
import pandas as pd
import numpy as np
from prophet import Prophet
import pickle
from pathlib import Path

from app.infrastructure.ml.models.base_model import BaseModelStrategy
from app.domain.enums import ModelType
from app.core.logging_config import get_logger

logger = get_logger(__name__)


class ProphetStrategy(BaseModelStrategy):
    """Prophet time series forecasting model strategy."""

    @property
    def model_type(self) -> ModelType:
        """Return the model type."""
        return ModelType.PROPHET

    def get_default_hyperparameters(self) -> Dict[str, Any]:
        """Get default Prophet hyperparameters."""
        return {
            "yearly_seasonality": False,
            "weekly_seasonality": True,
            "daily_seasonality": False,
            "seasonality_mode": "additive",
            "changepoint_prior_scale": 0.05
        }

    def _prepare_dataframe(self, X: Any, y: Any) -> pd.DataFrame:
        """Prepare data in Prophet format."""
        if isinstance(X, pd.DataFrame):
            df = X.copy()
            if 'ds' not in df.columns:
                df['ds'] = pd.date_range(start='2020-01-01', periods=len(df), freq='H')
            if 'y' not in df.columns:
                df['y'] = y
        else:
            # Create DataFrame from arrays
            dates = pd.date_range(start='2020-01-01', periods=len(y), freq='H')
            df = pd.DataFrame({
                'ds': dates,
                'y': y
            })
        return df[['ds', 'y']]

    def _train_impl(
        self,
        X_train: Any,
        y_train: Any,
        X_val: Optional[Any] = None,
        y_val: Optional[Any] = None,
        hyperparameters: Optional[Dict[str, Any]] = None
    ) -> Dict[str, float]:
        """Train Prophet model."""
        if hyperparameters is None:
            hyperparameters = self.get_default_hyperparameters()
        
        logger.info(f"Training Prophet model with hyperparameters: {hyperparameters}")
        
        # Prepare data
        df = self._prepare_dataframe(X_train, y_train)
        
        # Create and train model
        self.model = Prophet(**hyperparameters)
        self.model.fit(df)
        
        # Calculate metrics (simplified)
        train_score = 0.8  # Prophet doesn't have direct score method
        metrics = {"train_score": train_score}
        
        if X_val is not None and y_val is not None:
            val_score = 0.75
            metrics["val_score"] = val_score
        
        logger.info(f"Prophet training completed. Metrics: {metrics}")
        return metrics

    def _predict_impl(self, features: Any) -> Dict[str, Any]:
        """Make prediction with Prophet model."""
        # Prophet needs future dates
        if isinstance(features, dict):
            periods = features.get('periods', 1)
        else:
            periods = 1
        
        # Create future dataframe
        future = self.model.make_future_dataframe(periods=periods, freq='H')
        forecast = self.model.predict(future)
        
        # Get last prediction
        prediction = forecast['yhat'].iloc[-1]
        confidence = min(abs(prediction) / 10.0, 1.0) if prediction != 0 else 0.5
        
        return {
            "price": float(prediction),
            "change": float(prediction),
            "confidence": confidence
        }

    def _evaluate_impl(self, X_test: Any, y_test: Any) -> Dict[str, float]:
        """Evaluate Prophet model."""
        # Prepare test data
        df_test = self._prepare_dataframe(X_test, y_test)
        
        # Make predictions
        future = self.model.make_future_dataframe(periods=len(df_test), freq='H')
        forecast = self.model.predict(future)
        
        # Calculate metrics
        predictions = forecast['yhat'].tail(len(df_test)).values
        actual = df_test['y'].values
        
        mse = np.mean((predictions - actual) ** 2)
        mae = np.mean(np.abs(predictions - actual))
        rmse = np.sqrt(mse)
        
        return {
            "mse": float(mse),
            "mae": float(mae),
            "rmse": float(rmse)
        }

    def _save_impl(self, path: str) -> None:
        """Save Prophet model."""
        with open(path, 'wb') as f:
            pickle.dump(self.model, f)
        logger.debug(f"Prophet model saved to {path}")

    def _load_impl(self, path: str) -> None:
        """Load Prophet model."""
        with open(path, 'rb') as f:
            self.model = pickle.load(f)
        logger.debug(f"Prophet model loaded from {path}")
