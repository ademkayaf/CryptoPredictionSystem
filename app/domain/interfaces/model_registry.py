"""Model registry interface."""

from abc import ABC, abstractmethod
from typing import List, Optional

from app.domain.models.model_metadata import ModelMetadata
from app.domain.enums import ModelType


class IModelRegistry(ABC):
    """Interface for model registry."""

    @abstractmethod
    def get_metadata(self, model_id: str) -> Optional[ModelMetadata]:
        """Get model metadata by ID."""
        pass

    @abstractmethod
    def get_active_models(self, model_type: Optional[ModelType] = None) -> List:
        """Get active models."""
        pass

    @abstractmethod
    def set_active(self, model_id: str, active: bool) -> bool:
        """Set model active status."""
        pass

    @abstractmethod
    def set_weight(self, model_id: str, weight: float) -> bool:
        """Set model weight."""
        pass

    @abstractmethod
    def get_model(self, model_id: str):
        """Get model instance by ID."""
        pass
