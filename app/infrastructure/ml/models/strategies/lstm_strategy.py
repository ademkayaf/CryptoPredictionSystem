"""LSTM model strategy implementation."""

from typing import Any, Dict, Optional
import numpy as np
from tensorflow import keras
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense, Dropout
from pathlib import Path

from app.infrastructure.ml.models.base_model import BaseModelStrategy
from app.domain.enums import ModelType
from app.core.logging_config import get_logger

logger = get_logger(__name__)


class LSTMStrategy(BaseModelStrategy):
    """LSTM neural network model strategy."""

    @property
    def model_type(self) -> ModelType:
        """Return the model type."""
        return ModelType.LSTM

    def get_default_hyperparameters(self) -> Dict[str, Any]:
        """Get default LSTM hyperparameters."""
        return {
            "lstm_units": 50,
            "dropout_rate": 0.2,
            "dense_units": 1,
            "epochs": 50,
            "batch_size": 32,
            "learning_rate": 0.001
        }

    def _build_model(self, input_shape: tuple, hyperparameters: Dict[str, Any]) -> keras.Model:
        """Build LSTM model architecture."""
        model = Sequential([
            LSTM(
                units=hyperparameters.get("lstm_units", 50),
                return_sequences=False,
                input_shape=input_shape
            ),
            Dropout(hyperparameters.get("dropout_rate", 0.2)),
            Dense(units=hyperparameters.get("dense_units", 1))
        ])
        
        model.compile(
            optimizer=keras.optimizers.Adam(learning_rate=hyperparameters.get("learning_rate", 0.001)),
            loss='mse',
            metrics=['mae']
        )
        
        return model

    def _prepare_sequences(self, data: np.ndarray, sequence_length: int = 60) -> tuple:
        """Prepare sequences for LSTM input."""
        X, y = [], []
        for i in range(len(data) - sequence_length):
            X.append(data[i:i+sequence_length])
            y.append(data[i+sequence_length])
        return np.array(X), np.array(y)

    def _train_impl(
        self,
        X_train: Any,
        y_train: Any,
        X_val: Optional[Any] = None,
        y_val: Optional[Any] = None,
        hyperparameters: Optional[Dict[str, Any]] = None
    ) -> Dict[str, float]:
        """Train LSTM model."""
        if hyperparameters is None:
            hyperparameters = self.get_default_hyperparameters()
        
        logger.info(f"Training LSTM model with hyperparameters: {hyperparameters}")
        
        # Prepare data
        if isinstance(X_train, np.ndarray):
            sequence_length = 60
            X_seq, y_seq = self._prepare_sequences(X_train.flatten(), sequence_length)
        else:
            X_seq = np.array(X_train)
            y_seq = np.array(y_train)
        
        # Build model
        input_shape = (X_seq.shape[1], X_seq.shape[2] if len(X_seq.shape) > 2 else 1)
        self.model = self._build_model(input_shape, hyperparameters)
        
        # Train model
        epochs = hyperparameters.get("epochs", 50)
        batch_size = hyperparameters.get("batch_size", 32)
        
        validation_data = None
        if X_val is not None and y_val is not None:
            if isinstance(X_val, np.ndarray):
                X_val_seq, y_val_seq = self._prepare_sequences(X_val.flatten(), 60)
            else:
                X_val_seq = np.array(X_val)
                y_val_seq = np.array(y_val)
            validation_data = (X_val_seq, y_val_seq)
        
        history = self.model.fit(
            X_seq,
            y_seq,
            epochs=epochs,
            batch_size=batch_size,
            validation_data=validation_data,
            verbose=0
        )
        
        # Calculate metrics
        train_loss = float(history.history['loss'][-1])
        train_mae = float(history.history['mae'][-1])
        metrics = {
            "train_loss": train_loss,
            "train_mae": train_mae
        }
        
        if validation_data:
            val_loss = float(history.history['val_loss'][-1])
            val_mae = float(history.history['val_mae'][-1])
            metrics["val_loss"] = val_loss
            metrics["val_mae"] = val_mae
        
        logger.info(f"LSTM training completed. Metrics: {metrics}")
        return metrics

    def _predict_impl(self, features: Any) -> Dict[str, Any]:
        """Make prediction with LSTM model."""
        if isinstance(features, dict):
            feature_array = np.array([list(features.values())])
        else:
            feature_array = np.array(features)
        
        # Reshape for LSTM input
        if len(feature_array.shape) == 1:
            feature_array = feature_array.reshape(1, -1, 1)
        elif len(feature_array.shape) == 2:
            feature_array = feature_array.reshape(1, feature_array.shape[0], feature_array.shape[1])
        
        prediction = self.model.predict(feature_array, verbose=0)[0][0]
        
        confidence = min(abs(prediction) / 10.0, 1.0) if prediction != 0 else 0.5
        
        return {
            "price": float(prediction),
            "change": float(prediction),
            "confidence": confidence
        }

    def _evaluate_impl(self, X_test: Any, y_test: Any) -> Dict[str, float]:
        """Evaluate LSTM model."""
        if isinstance(X_test, np.ndarray):
            X_test_seq, y_test_seq = self._prepare_sequences(X_test.flatten(), 60)
        else:
            X_test_seq = np.array(X_test)
            y_test_seq = np.array(y_test)
        
        results = self.model.evaluate(X_test_seq, y_test_seq, verbose=0)
        
        predictions = self.model.predict(X_test_seq, verbose=0)
        mse = np.mean((predictions.flatten() - y_test_seq) ** 2)
        rmse = np.sqrt(mse)
        
        return {
            "loss": float(results[0]),
            "mae": float(results[1]),
            "mse": float(mse),
            "rmse": float(rmse)
        }

    def _save_impl(self, path: str) -> None:
        """Save LSTM model."""
        self.model.save(path)
        logger.debug(f"LSTM model saved to {path}")

    def _load_impl(self, path: str) -> None:
        """Load LSTM model."""
        self.model = keras.models.load_model(path)
        logger.debug(f"LSTM model loaded from {path}")
