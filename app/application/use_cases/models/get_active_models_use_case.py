"""Get active models use case."""

from app.domain.interfaces.model_registry import IModelRegistry
from app.application.dto.model_dto import GetActiveModelsRequest, GetActiveModelsResponse
from app.core.logging_config import get_logger

logger = get_logger(__name__)


class GetActiveModelsUseCase:
    """Use case for getting active models."""

    def __init__(self, model_registry: IModelRegistry):
        """
        Initialize use case.
        
        Args:
            model_registry: Model registry interface
        """
        self._model_registry = model_registry

    def execute(self, request: GetActiveModelsRequest) -> GetActiveModelsResponse:
        """
        Execute the use case.
        
        Args:
            request: Get active models request
            
        Returns:
            Get active models response
        """
        logger.info(f"Getting active models (type: {request.model_type})")
        
        # Get active models from registry
        active_models = self._model_registry.get_active_models(request.model_type)
        
        # Convert to metadata list
        models = []
        for model in active_models:
            if hasattr(model, 'model_type'):
                model_id = model.model_type.value
                metadata = self._model_registry.get_metadata(model_id)
                if metadata:
                    models.append(metadata)
        
        return GetActiveModelsResponse(models=models)
