"""Training DTOs."""

from dataclasses import dataclass
from typing import List, Optional, Dict, Any

from app.domain.enums import ModelType
from app.domain.models.model_metadata import ModelMetadata


@dataclass
class TrainModelsRequest:
    """Request for training models."""
    X_train: Any
    y_train: Any
    X_val: Optional[Any] = None
    y_val: Optional[Any] = None
    model_types: Optional[List[ModelType]] = None
    hyperparameters: Optional[Dict[ModelType, Dict[str, Any]]] = None


@dataclass
class TrainModelsResponse:
    """Response for training models."""
    models: List[ModelMetadata]
    total_trained: int
