"""Automatic training pipeline."""

from typing import List, Optional, Dict, Any
from datetime import datetime
import uuid
from concurrent.futures import ThreadPoolExecutor, as_completed

from app.domain.enums import ModelType, ModelStatus, TrainingJobStatus
from app.domain.models.model_metadata import ModelMetadata
from app.domain.interfaces.training_pipeline import ITrainingPipeline
from app.infrastructure.ml.training.model_trainer import ModelTrainer
from app.infrastructure.ml.training.hyperparameter_tuner import HyperparameterTuner
from app.infrastructure.data.processors.advanced_data_processor import AdvancedDataProcessor
from app.infrastructure.data.validators.data_validator import DataValidator
from app.infrastructure.ml.models.registry import model_registry
from app.core.logging_config import get_logger
from app.core.exceptions import ModelTrainingError

logger = get_logger(__name__)


class AutoTrainingPipeline(ITrainingPipeline):
    """Automatic training pipeline for multiple models."""

    def __init__(
        self,
        model_types: Optional[List[ModelType]] = None,
        use_hyperparameter_tuning: bool = False
    ):
        """
        Initialize training pipeline.
        
        Args:
            model_types: List of model types to train (default: all)
            use_hyperparameter_tuning: Whether to use hyperparameter tuning
        """
        if model_types is None:
            model_types = [
                ModelType.XGBOOST,
                ModelType.RANDOM_FOREST,
                ModelType.LIGHTGBM,
                ModelType.LSTM,
                ModelType.PROPHET
            ]
        
        self.model_types = model_types
        self.use_hyperparameter_tuning = use_hyperparameter_tuning
        self.data_processor = AdvancedDataProcessor()
        self.validator = DataValidator()

    def run(
        self,
        X_train: Any,
        y_train: Any,
        X_val: Optional[Any] = None,
        y_val: Optional[Any] = None,
        hyperparameters: Optional[Dict[ModelType, Dict[str, Any]]] = None
    ) -> List[ModelMetadata]:
        """
        Run automatic training pipeline.
        
        Args:
            X_train: Training features
            y_train: Training targets
            X_val: Validation features (optional)
            y_val: Validation targets (optional)
            hyperparameters: Optional hyperparameters per model type
            
        Returns:
            List of trained model metadata
        """
        logger.info(f"Starting automatic training pipeline for {len(self.model_types)} models")
        
        # Process data
        processed_X = self.data_processor.process(X_train)
        
        # Validate data
        if not self.validator.validate_features(processed_X):
            raise ModelTrainingError("Data validation failed")
        
        # Train models (parallel)
        results = []
        with ThreadPoolExecutor(max_workers=len(self.model_types)) as executor:
            futures = {}
            
            for model_type in self.model_types:
                model_hyperparams = None
                if hyperparameters and model_type in hyperparameters:
                    model_hyperparams = hyperparameters[model_type]
                elif self.use_hyperparameter_tuning:
                    model_hyperparams = HyperparameterTuner.tune_hyperparameters(
                        model_type, processed_X, y_train
                    )
                
                future = executor.submit(
                    self._train_single_model,
                    model_type,
                    processed_X,
                    y_train,
                    X_val,
                    y_val,
                    model_hyperparams
                )
                futures[future] = model_type
            
            for future in as_completed(futures):
                model_type = futures[future]
                try:
                    metadata = future.result()
                    results.append(metadata)
                    logger.info(f"Successfully trained {model_type.value} model: {metadata.model_id}")
                except Exception as e:
                    logger.error(f"Failed to train {model_type.value} model: {e}")
        
        logger.info(f"Training pipeline completed. {len(results)}/{len(self.model_types)} models trained successfully")
        return results

    def _train_single_model(
        self,
        model_type: ModelType,
        X_train: Any,
        y_train: Any,
        X_val: Optional[Any],
        y_val: Optional[Any],
        hyperparameters: Optional[Dict[str, Any]]
    ) -> ModelMetadata:
        """Train a single model."""
        return ModelTrainer.train_model(
            model_type,
            X_train,
            y_train,
            X_val,
            y_val,
            hyperparameters
        )
