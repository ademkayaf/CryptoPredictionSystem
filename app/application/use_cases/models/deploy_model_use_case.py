"""Deploy model use case."""

from app.domain.interfaces.model_registry import IModelRegistry
from app.domain.interfaces.repository import IRepository
from app.domain.models.model_metadata import ModelMetadata
from app.application.dto.model_dto import DeployModelRequest
from app.core.logging_config import get_logger
from pathlib import Path

logger = get_logger(__name__)


class DeployModelUseCase:
    """Use case for deploying models."""

    def __init__(
        self,
        model_registry: IModelRegistry,
        model_repository: IRepository[ModelMetadata]
    ):
        """
        Initialize use case.
        
        Args:
            model_registry: Model registry interface
            model_repository: Model repository interface
        """
        self._model_registry = model_registry
        self._model_repository = model_repository

    def execute(self, request: DeployModelRequest) -> bool:
        """
        Execute the use case.
        
        Args:
            request: Deploy model request
            
        Returns:
            True if successful
        """
        logger.info(f"Deploying model: {request.model_id}")
        
        try:
            # Get model metadata
            metadata = self._model_registry.get_metadata(request.model_id)
            if not metadata:
                logger.error(f"Model {request.model_id} not found")
                return False
            
            # Load model if file exists
            if metadata.file_path and Path(metadata.file_path).exists():
                model = self._model_registry.get_model(request.model_id)
                if model and hasattr(model, 'load'):
                    model.load(metadata.file_path)
            
            # Activate/deactivate model
            self._model_registry.set_active(request.model_id, request.activate)
            
            # Update repository
            metadata.is_active = request.activate
            self._model_repository.update(metadata)
            
            logger.info(f"Model {request.model_id} deployed (active: {request.activate})")
            return True
        except Exception as e:
            logger.error(f"Failed to deploy model {request.model_id}: {e}")
            return False
