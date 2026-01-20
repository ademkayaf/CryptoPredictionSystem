"""Model Registry - Centralized model management."""

from typing import Dict, List, Optional, Any
from pathlib import Path
from datetime import datetime
import uuid

from app.domain.enums import ModelType, ModelStatus
from app.domain.models.model_metadata import ModelMetadata
from app.domain.interfaces.model_strategy import IModelStrategy
from app.domain.interfaces.model_registry import IModelRegistry
from app.infrastructure.ml.models.base_model import BaseModelStrategy
from app.core.logging_config import get_logger
from app.core.exceptions import ModelNotFoundError, ModelException

logger = get_logger(__name__)


class ModelRegistry(IModelRegistry):
    """Central registry for managing ML models."""

    def __init__(self):
        """Initialize model registry."""
        self._models: Dict[str, IModelStrategy] = {}
        self._metadata: Dict[str, ModelMetadata] = {}
        self._model_types: Dict[ModelType, List[str]] = {model_type: [] for model_type in ModelType}

    def register(
        self,
        model: IModelStrategy,
        metadata: Optional[ModelMetadata] = None
    ) -> str:
        """
        Register a model in the registry.
        
        Args:
            model: Model strategy instance
            metadata: Optional model metadata
            
        Returns:
            Model ID
        """
        if metadata is None:
            # Generate metadata from model info
            model_info = model.get_model_info()
            metadata = ModelMetadata(
                model_id=model_info.get('model_id', str(uuid.uuid4())),
                model_type=ModelType(model_info['model_type']),
                version=model_info.get('version', '1.0.0'),
                status=ModelStatus.ACTIVE,
                created_at=datetime.utcnow(),
                performance_metrics=model_info.get('performance_metrics', {}),
                hyperparameters=model_info.get('hyperparameters', {}),
                is_active=model_info.get('is_active', True),
                weight=model_info.get('weight', 1.0)
            )
        
        model_id = metadata.model_id
        
        # Register model
        self._models[model_id] = model
        self._metadata[model_id] = metadata
        self._model_types[metadata.model_type].append(model_id)
        
        logger.info(f"Registered model: {model_id} ({metadata.model_type.value})")
        return model_id

    def get_model(self, model_id: str) -> Optional[Any]:
        """
        Get a model by ID.
        
        Args:
            model_id: Model ID
            
        Returns:
            Model strategy instance or None if not found
        """
        return self._models.get(model_id)

    def get_metadata(self, model_id: str) -> Optional[ModelMetadata]:
        """
        Get model metadata by ID.
        
        Args:
            model_id: Model ID
            
        Returns:
            Model metadata or None if not found
        """
        return self._metadata.get(model_id)

    def get_active_models(
        self,
        model_type: Optional[ModelType] = None
    ) -> List[IModelStrategy]:
        """
        Get all active models, optionally filtered by type.
        
        Args:
            model_type: Optional model type filter
            
        Returns:
            List of active model strategies
        """
        active_models = []
        
        if model_type:
            model_ids = self._model_types.get(model_type, [])
        else:
            model_ids = list(self._models.keys())
        
        for model_id in model_ids:
            metadata = self._metadata.get(model_id)
            if metadata and metadata.is_active:
                active_models.append(self._models[model_id])
        
        return active_models

    def get_all_models(self) -> List[IModelStrategy]:
        """
        Get all registered models.
        
        Returns:
            List of all model strategies
        """
        return list(self._models.values())

    def unregister(self, model_id: str) -> bool:
        """
        Unregister a model from the registry.
        
        Args:
            model_id: Model ID
            
        Returns:
            True if model was unregistered
        """
        if model_id not in self._models:
            return False
        
        metadata = self._metadata.get(model_id)
        if metadata:
            self._model_types[metadata.model_type].remove(model_id)
        
        del self._models[model_id]
        del self._metadata[model_id]
        
        logger.info(f"Unregistered model: {model_id}")
        return True

    def update_metadata(self, model_id: str, metadata: ModelMetadata) -> None:
        """
        Update model metadata.
        
        Args:
            model_id: Model ID
            metadata: Updated metadata
            
        Raises:
            ModelNotFoundError: If model not found
        """
        if model_id not in self._metadata:
            raise ModelNotFoundError(f"Model {model_id} not found in registry")
        
        self._metadata[model_id] = metadata
        logger.debug(f"Updated metadata for model: {model_id}")

    def set_active(self, model_id: str, active: bool) -> bool:
        """
        Set model active status.
        
        Args:
            model_id: Model ID
            active: Active status
            
        Returns:
            True if successful, False if model not found
        """
        if model_id not in self._metadata:
            return False
        
        self._metadata[model_id].is_active = active
        logger.info(f"Set model {model_id} active status to {active}")
        return True

    def set_weight(self, model_id: str, weight: float) -> bool:
        """
        Set model weight for ensemble.
        
        Args:
            model_id: Model ID
            weight: Weight value (0.0 to 1.0)
            
        Returns:
            True if successful, False if model not found or weight invalid
        """
        if model_id not in self._metadata:
            return False
        
        if not (0.0 <= weight <= 1.0):
            return False
        
        self._metadata[model_id].weight = weight
        logger.debug(f"Set weight for model {model_id} to {weight}")
        return True

    def get_models_by_type(self, model_type: ModelType) -> List[IModelStrategy]:
        """
        Get all models of a specific type.
        
        Args:
            model_type: Model type
            
        Returns:
            List of model strategies
        """
        model_ids = self._model_types.get(model_type, [])
        return [self._models[model_id] for model_id in model_ids if model_id in self._models]

    def count(self) -> int:
        """
        Get total number of registered models.
        
        Returns:
            Total count
        """
        return len(self._models)

    def clear(self) -> None:
        """Clear all models from registry."""
        self._models.clear()
        self._metadata.clear()
        self._model_types = {model_type: [] for model_type in ModelType}
        logger.info("Cleared model registry")


# Global model registry instance
model_registry = ModelRegistry()
