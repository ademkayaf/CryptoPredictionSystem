"""Model metadata domain model."""

from dataclasses import dataclass
from datetime import datetime
from typing import Optional, Dict, Any

from app.domain.enums import ModelType, ModelStatus


@dataclass
class ModelMetadata:
    """Model metadata domain model."""
    model_id: str
    model_type: ModelType
    version: str
    status: ModelStatus
    created_at: datetime
    performance_metrics: Dict[str, float]
    hyperparameters: Dict[str, Any]
    training_data_hash: Optional[str] = None
    file_path: Optional[str] = None
    is_active: bool = False
    weight: float = 1.0
    metadata: Optional[Dict[str, Any]] = None

    def __post_init__(self):
        """Validate model metadata."""
        if not (0.0 <= self.weight <= 1.0):
            raise ValueError("Weight must be between 0.0 and 1.0")
    
    def get_primary_metric(self) -> Optional[float]:
        """Get primary performance metric (R2 or accuracy)."""
        if 'r2' in self.performance_metrics:
            return self.performance_metrics['r2']
        if 'accuracy' in self.performance_metrics:
            return self.performance_metrics['accuracy']
        return None
    
    def is_performing_well(self, threshold: float = 0.7) -> bool:
        """Check if model is performing well."""
        primary_metric = self.get_primary_metric()
        if primary_metric is None:
            return False
        return primary_metric >= threshold
    
    def should_be_active(self, min_performance: float = 0.6) -> bool:
        """Determine if model should be active based on performance."""
        return (
            self.is_performing_well(min_performance) and
            self.status == ModelStatus.ACTIVE
        )
    
    def get_performance_score(self) -> float:
        """Get overall performance score (0-1)."""
        primary_metric = self.get_primary_metric()
        if primary_metric is None:
            return 0.0
        
        # Normalize to 0-1 range
        return min(1.0, max(0.0, primary_metric))
    
    def can_be_deployed(self) -> bool:
        """Check if model can be deployed."""
        return (
            self.status == ModelStatus.TRAINED or
            self.status == ModelStatus.ACTIVE
        ) and self.get_performance_score() >= 0.5
