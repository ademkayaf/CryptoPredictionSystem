"""Dependency Injection container for application dependencies."""

from typing import Callable, Any, Optional
from functools import lru_cache
from sqlalchemy.orm import Session

from app.infrastructure.database.session import get_db_session
from app.infrastructure.cache.redis_client import RedisClient
from app.infrastructure.database.repositories.prediction_repository import PredictionRepository
from app.infrastructure.database.repositories.model_repository import ModelRepository
from app.infrastructure.database.repositories.signal_repository import SignalRepository
from app.infrastructure.ml.prediction.prediction_engine import PredictionEngine
from app.infrastructure.ml.training.auto_training_pipeline import AutoTrainingPipeline
from app.infrastructure.ml.models.registry import model_registry
from app.infrastructure.services.adaptive_behavior_service import AdaptiveBehaviorService
from app.application.use_cases.predictions.create_prediction_use_case import CreatePredictionUseCase
from app.application.use_cases.predictions.get_prediction_history_use_case import GetPredictionHistoryUseCase
from app.application.use_cases.training.train_models_use_case import TrainModelsUseCase
from app.application.use_cases.models.deploy_model_use_case import DeployModelUseCase
from app.application.use_cases.models.get_active_models_use_case import GetActiveModelsUseCase


class Container:
    """Simple dependency injection container."""
    
    def __init__(self):
        """Initialize container."""
        self._singletons: dict[str, Any] = {}
        self._factories: dict[str, Callable] = {}
    
    def register_singleton(self, name: str, instance: Any):
        """Register a singleton instance."""
        self._singletons[name] = instance
    
    def register_factory(self, name: str, factory: Callable):
        """Register a factory function."""
        self._factories[name] = factory
    
    def get(self, name: str, *args, **kwargs) -> Any:
        """Get an instance by name."""
        if name in self._singletons:
            return self._singletons[name]
        if name in self._factories:
            return self._factories[name](*args, **kwargs)
        raise ValueError(f"Dependency '{name}' not found")


# Global container instance
_container = Container()


def get_container() -> Container:
    """Get the global container instance."""
    return _container


def setup_container():
    """Setup and configure the DI container."""
    # Infrastructure singletons
    _container.register_singleton("redis_client", RedisClient())
    
    # Factories that need database session
    def prediction_repository_factory(db: Session) -> PredictionRepository:
        return PredictionRepository(db)
    
    def model_repository_factory(db: Session) -> ModelRepository:
        return ModelRepository(db)
    
    def signal_repository_factory(db: Session) -> SignalRepository:
        return SignalRepository(db)
    
    _container.register_factory("prediction_repository", prediction_repository_factory)
    _container.register_factory("model_repository", model_repository_factory)
    _container.register_factory("signal_repository", signal_repository_factory)
    
    # Domain services (singletons)
    _container.register_singleton("prediction_engine", PredictionEngine())
    _container.register_singleton("training_pipeline", AutoTrainingPipeline())
    _container.register_singleton("model_registry", model_registry)
    _container.register_singleton("adaptive_service", AdaptiveBehaviorService())
    
    # Use cases (factories that depend on other services)
    def create_prediction_use_case_factory(db: Session) -> CreatePredictionUseCase:
        prediction_engine = _container.get("prediction_engine")
        prediction_repo = _container.get("prediction_repository", db)
        adaptive_service = _container.get("adaptive_service")
        return CreatePredictionUseCase(prediction_engine, prediction_repo, adaptive_service)
    
    def get_prediction_history_use_case_factory(db: Session) -> GetPredictionHistoryUseCase:
        prediction_repo = _container.get("prediction_repository", db)
        return GetPredictionHistoryUseCase(prediction_repo)
    
    def train_models_use_case_factory(db: Session) -> TrainModelsUseCase:
        training_pipeline = _container.get("training_pipeline")
        model_repo = _container.get("model_repository", db)
        return TrainModelsUseCase(training_pipeline, model_repo)
    
    def deploy_model_use_case_factory(db: Session) -> DeployModelUseCase:
        model_registry = _container.get("model_registry")
        model_repo = _container.get("model_repository", db)
        return DeployModelUseCase(model_registry, model_repo)
    
    def get_active_models_use_case_factory() -> GetActiveModelsUseCase:
        model_registry = _container.get("model_registry")
        return GetActiveModelsUseCase(model_registry)
    
    _container.register_factory("create_prediction_use_case", create_prediction_use_case_factory)
    _container.register_factory("get_prediction_history_use_case", get_prediction_history_use_case_factory)
    _container.register_factory("train_models_use_case", train_models_use_case_factory)
    _container.register_factory("deploy_model_use_case", deploy_model_use_case_factory)
    _container.register_factory("get_active_models_use_case", get_active_models_use_case_factory)


# Initialize container on import
setup_container()
