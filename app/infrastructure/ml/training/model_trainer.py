"""Model trainer for training ML models."""

from typing import Any, Dict, Optional
from pathlib import Path
from datetime import datetime
import uuid

from app.domain.enums import ModelType, ModelStatus
from app.domain.models.model_metadata import ModelMetadata
from app.domain.interfaces.model_strategy import IModelStrategy
from app.infrastructure.ml.models.base_model import BaseModelStrategy
from app.infrastructure.ml.models.strategies.xgboost_strategy import XGBoostStrategy
from app.infrastructure.ml.models.strategies.random_forest_strategy import RandomForestStrategy
from app.infrastructure.ml.models.strategies.lightgbm_strategy import LightGBMStrategy
from app.infrastructure.ml.models.strategies.lstm_strategy import LSTMStrategy
from app.infrastructure.ml.models.strategies.prophet_strategy import ProphetStrategy
from app.infrastructure.ml.models.registry import model_registry
from app.config import settings
from app.core.logging_config import get_logger
from app.core.exceptions import ModelTrainingError

logger = get_logger(__name__)


class ModelTrainer:
    """Trainer for ML models."""

    _model_factories = {
        ModelType.XGBOOST: XGBoostStrategy,
        ModelType.RANDOM_FOREST: RandomForestStrategy,
        ModelType.LIGHTGBM: LightGBMStrategy,
        ModelType.LSTM: LSTMStrategy,
        ModelType.PROPHET: ProphetStrategy,
    }

    @classmethod
    def create_model(cls, model_type: ModelType) -> IModelStrategy:
        """
        Create a model instance for the given type.
        
        Args:
            model_type: Type of model to create
            
        Returns:
            Model strategy instance
        """
        factory = cls._model_factories.get(model_type)
        if not factory:
            raise ValueError(f"Unsupported model type: {model_type}")
        
        return factory()

    @classmethod
    def train_model(
        cls,
        model_type: ModelType,
        X_train: Any,
        y_train: Any,
        X_val: Optional[Any] = None,
        y_val: Optional[Any] = None,
        hyperparameters: Optional[Dict[str, Any]] = None
    ) -> ModelMetadata:
        """
        Train a model.
        
        Args:
            model_type: Type of model to train
            X_train: Training features
            y_train: Training targets
            X_val: Validation features (optional)
            y_val: Validation targets (optional)
            hyperparameters: Model hyperparameters
            
        Returns:
            Model metadata with training results
        """
        logger.info(f"Training {model_type.value} model")
        
        try:
            # Create model
            model = cls.create_model(model_type)
            
            # Train model
            metadata = model.train(X_train, y_train, X_val, y_val, hyperparameters)
            
            # Save model
            model_path = Path(settings.MODEL_STORAGE_PATH) / f"{metadata.model_id}.pkl"
            model.save(str(model_path))
            metadata.file_path = str(model_path.absolute())
            
            # Register model
            model_registry.register(model, metadata)
            
            logger.info(f"Model training completed: {metadata.model_id}")
            return metadata
            
        except Exception as e:
            logger.error(f"Model training failed: {e}")
            raise ModelTrainingError(f"Training failed for {model_type.value}: {e}")
