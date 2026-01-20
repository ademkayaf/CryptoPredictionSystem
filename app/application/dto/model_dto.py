"""Model DTOs."""

from dataclasses import dataclass
from typing import List, Optional

from app.domain.enums import ModelType
from app.domain.models.model_metadata import ModelMetadata


@dataclass
class DeployModelRequest:
    """Request for deploying a model."""
    model_id: str
    activate: bool = True


@dataclass
class GetActiveModelsRequest:
    """Request for getting active models."""
    model_type: Optional[ModelType] = None


@dataclass
class GetActiveModelsResponse:
    """Response for getting active models."""
    models: List[ModelMetadata]
