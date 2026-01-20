"""Train models use case."""

from app.domain.interfaces.training_pipeline import ITrainingPipeline
from app.domain.interfaces.repository import IRepository
from app.domain.models.model_metadata import ModelMetadata
from app.application.dto.training_dto import TrainModelsRequest, TrainModelsResponse
from app.core.logging_config import get_logger

logger = get_logger(__name__)


class TrainModelsUseCase:
    """Use case for training models."""

    def __init__(
        self,
        training_pipeline: ITrainingPipeline,
        model_repository: IRepository[ModelMetadata]
    ):
        """
        Initialize use case.
        
        Args:
            training_pipeline: Training pipeline interface
            model_repository: Model repository interface
        """
        self._training_pipeline = training_pipeline
        self._model_repository = model_repository

    def execute(self, request: TrainModelsRequest) -> TrainModelsResponse:
        """
        Execute the use case.
        
        Args:
            request: Train models request
            
        Returns:
            Train models response
        """
        logger.info("Starting model training")
        
        # Set model types if provided
        if request.model_types and hasattr(self._training_pipeline, 'model_types'):
            self._training_pipeline.model_types = request.model_types
        
        # Run training pipeline
        trained_models = self._training_pipeline.run(
            request.X_train,
            request.y_train,
            request.X_val,
            request.y_val,
            request.hyperparameters
        )
        
        # Save models to repository
        saved_models = []
        for model in trained_models:
            try:
                saved_model = self._model_repository.create(model)
                saved_models.append(saved_model)
            except Exception as e:
                logger.warning(f"Failed to save model {model.model_id}: {e}")
                saved_models.append(model)  # Still return it even if save failed
        
        return TrainModelsResponse(
            models=saved_models,
            total_trained=len(saved_models)
        )
