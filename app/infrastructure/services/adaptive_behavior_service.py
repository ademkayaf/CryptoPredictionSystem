"""Adaptive behavior service - adjusts model weights based on performance."""

from typing import List, Dict, Optional
from datetime import datetime, timedelta

from app.domain.enums import ModelType, ModelStatus
from app.domain.models.model_metadata import ModelMetadata
from app.domain.interfaces.adaptive_behavior import IAdaptiveBehaviorService
from app.infrastructure.ml.models.registry import model_registry
from app.infrastructure.database.repositories.model_repository import ModelRepository
from app.infrastructure.database.session import get_db_session
from app.core.logging_config import get_logger
from app.config import settings

logger = get_logger(__name__)


class AdaptiveBehaviorService(IAdaptiveBehaviorService):
    """Service for adaptive model behavior based on performance."""

    def __init__(self):
        """Initialize adaptive behavior service."""
        self.min_performance_threshold = 0.5
        self.performance_window_days = 7

    def update_model_weights(self) -> Dict[str, float]:
        """
        Update model weights based on recent performance.
        
        Returns:
            Dictionary of updated model weights
        """
        if not settings.ENABLE_ADAPTIVE_BEHAVIOR:
            logger.debug("Adaptive behavior is disabled")
            return {}
        
        logger.info("Updating model weights based on performance")
        
        updated_weights = {}
        active_models = model_registry.get_active_models()
        
        if not active_models:
            logger.warning("No active models found")
            return {}
        
        # Get performance metrics for each model
        performances = {}
        for model in active_models:
            try:
                metadata = model_registry.get_metadata(model.model_type.value)
                if metadata:
                    # Use R2 score or accuracy as performance metric
                    performance = metadata.performance_metrics.get('r2', 0.5)
                    if 'accuracy' in metadata.performance_metrics:
                        performance = metadata.performance_metrics['accuracy']
                    
                    performances[metadata.model_id] = max(0.0, min(1.0, performance))
            except Exception as e:
                logger.warning(f"Failed to get performance for model: {e}")
                continue
        
        if not performances:
            logger.warning("No performance metrics available")
            return {}
        
        # Normalize weights based on performance
        total_performance = sum(performances.values())
        if total_performance > 0:
            for model_id, performance in performances.items():
                # Weight is proportional to performance
                weight = performance / total_performance if total_performance > 0 else 1.0 / len(performances)
                
                # Apply minimum weight threshold
                if performance < self.min_performance_threshold:
                    weight = weight * 0.5  # Reduce weight for low-performing models
                
                model_registry.set_weight(model_id, weight)
                updated_weights[model_id] = weight
                logger.debug(f"Updated weight for {model_id}: {weight:.3f} (performance: {performance:.3f})")
        
        logger.info(f"Updated weights for {len(updated_weights)} models")
        return updated_weights

    def disable_low_performing_models(self, threshold: Optional[float] = None) -> List[str]:
        """
        Disable models with performance below threshold.
        
        Args:
            threshold: Performance threshold (default: min_performance_threshold)
            
        Returns:
            List of disabled model IDs
        """
        threshold = threshold or self.min_performance_threshold
        
        logger.info(f"Disabling models with performance < {threshold}")
        
        disabled_models = []
        active_models = model_registry.get_active_models()
        
        for model in active_models:
            try:
                metadata = model_registry.get_metadata(model.model_type.value)
                if metadata:
                    performance = metadata.performance_metrics.get('r2', 0.5)
                    if 'accuracy' in metadata.performance_metrics:
                        performance = metadata.performance_metrics['accuracy']
                    
                    if performance < threshold:
                        model_registry.set_active(metadata.model_id, False)
                        disabled_models.append(metadata.model_id)
                        logger.info(f"Disabled model {metadata.model_id} (performance: {performance:.3f})")
            except Exception as e:
                logger.warning(f"Failed to check model performance: {e}")
                continue
        
        return disabled_models
