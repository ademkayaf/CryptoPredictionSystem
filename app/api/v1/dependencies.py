"""FastAPI dependencies."""

from typing import Generator
from sqlalchemy.orm import Session
from fastapi import Depends

from app.infrastructure.database.base import SessionLocal
from app.infrastructure.di.container import get_container
from app.application.use_cases.predictions.create_prediction_use_case import CreatePredictionUseCase
from app.application.use_cases.predictions.get_prediction_history_use_case import GetPredictionHistoryUseCase
from app.application.use_cases.training.train_models_use_case import TrainModelsUseCase
from app.application.use_cases.models.deploy_model_use_case import DeployModelUseCase
from app.application.use_cases.models.get_active_models_use_case import GetActiveModelsUseCase
from app.infrastructure.services.data_collection_service import DataCollectionService


def get_db() -> Generator[Session, None, None]:
    """Get database session."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_create_prediction_use_case(db: Session = Depends(get_db)) -> CreatePredictionUseCase:
    """Get create prediction use case."""
    container = get_container()
    return container.get("create_prediction_use_case", db)


def get_prediction_history_use_case(db: Session = Depends(get_db)) -> GetPredictionHistoryUseCase:
    """Get prediction history use case."""
    container = get_container()
    return container.get("get_prediction_history_use_case", db)


def get_train_models_use_case(db: Session = Depends(get_db)) -> TrainModelsUseCase:
    """Get train models use case."""
    container = get_container()
    return container.get("train_models_use_case", db)


def get_deploy_model_use_case(db: Session = Depends(get_db)) -> DeployModelUseCase:
    """Get deploy model use case."""
    container = get_container()
    return container.get("deploy_model_use_case", db)


def get_active_models_use_case() -> GetActiveModelsUseCase:
    """Get active models use case."""
    container = get_container()
    return container.get("get_active_models_use_case")


def get_data_collection_service() -> DataCollectionService:
    """Get data collection service."""
    from app.infrastructure.services.data_collection_service import DataCollectionService
    return DataCollectionService()
