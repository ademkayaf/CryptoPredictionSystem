"""Training API routes."""

from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from pydantic import BaseModel
from typing import List, Optional, Dict, Any

from app.api.v1.dependencies import get_train_models_use_case, get_db
from app.application.use_cases.training.train_models_use_case import TrainModelsUseCase
from app.application.dto.training_dto import TrainModelsRequest
from app.domain.enums import ModelType
from app.core.logging_config import get_logger

logger = get_logger(__name__)

router = APIRouter()


class TrainingRequest(BaseModel):
    """Training request model."""
    X_train: List[List[float]]
    y_train: List[float]
    X_val: Optional[List[List[float]]] = None
    y_val: Optional[List[float]] = None
    model_types: Optional[List[str]] = None
    hyperparameters: Optional[Dict[str, Dict[str, Any]]] = None


class TrainingResponse(BaseModel):
    """Training response model."""
    job_id: str
    status: str
    models_trained: int


@router.post("/train", response_model=TrainingResponse)
async def train_models(
    request: TrainingRequest,
    background_tasks: BackgroundTasks,
    db = Depends(get_db),
    use_case: TrainModelsUseCase = Depends(get_train_models_use_case)
):
    """Train models."""
    try:
        import numpy as np
        
        # Convert to numpy arrays
        X_train = np.array(request.X_train)
        y_train = np.array(request.y_train)
        X_val = np.array(request.X_val) if request.X_val else None
        y_val = np.array(request.y_val) if request.y_val else None
        
        # Convert model types
        model_types = None
        if request.model_types:
            model_types = [ModelType(mt) for mt in request.model_types]
        
        # Convert hyperparameters
        hyperparams = None
        if request.hyperparameters:
            hyperparams = {ModelType(k): v for k, v in request.hyperparameters.items()}
        
        # Create use case request
        train_request = TrainModelsRequest(
            X_train=X_train,
            y_train=y_train,
            X_val=X_val,
            y_val=y_val,
            model_types=model_types,
            hyperparameters=hyperparams
        )
        
        # Execute use case
        response = use_case.execute(train_request)
        
        return TrainingResponse(
            job_id="training_completed",
            status="completed",
            models_trained=response.total_trained
        )
    except Exception as e:
        logger.error(f"Training failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))
