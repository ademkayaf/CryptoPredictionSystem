"""Model management API routes."""

from fastapi import APIRouter, Depends, HTTPException
from typing import List, Optional
from pydantic import BaseModel

from app.api.v1.dependencies import get_active_models_use_case, get_deploy_model_use_case, get_db
from app.application.use_cases.models.get_active_models_use_case import GetActiveModelsUseCase
from app.application.use_cases.models.deploy_model_use_case import DeployModelUseCase
from app.application.dto.model_dto import GetActiveModelsRequest, DeployModelRequest
from app.domain.enums import ModelType
from app.core.logging_config import get_logger

logger = get_logger(__name__)

router = APIRouter()


class ModelInfo(BaseModel):
    """Model information response."""
    model_id: str
    model_type: str
    version: str
    status: str
    is_active: bool
    weight: float
    performance_metrics: dict


@router.get("/models", response_model=List[ModelInfo])
async def get_models(
    model_type: Optional[str] = None,
    use_case: GetActiveModelsUseCase = Depends(get_active_models_use_case)
):
    """Get all models."""
    try:
        filter_type = ModelType(model_type) if model_type else None
        request = GetActiveModelsRequest(model_type=filter_type)
        response = use_case.execute(request)
        
        return [
            ModelInfo(
                model_id=m.model_id,
                model_type=m.model_type.value,
                version=m.version,
                status=m.status.value,
                is_active=m.is_active,
                weight=m.weight,
                performance_metrics=m.performance_metrics
            )
            for m in response.models
        ]
    except Exception as e:
        logger.error(f"Failed to get models: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/models/{model_id}/deploy")
async def deploy_model(
    model_id: str,
    activate: bool = True,
    db = Depends(get_db),
    use_case: DeployModelUseCase = Depends(get_deploy_model_use_case)
):
    """Deploy a model."""
    try:
        request = DeployModelRequest(model_id=model_id, activate=activate)
        success = use_case.execute(request)
        if not success:
            raise HTTPException(status_code=404, detail="Model not found")
        return {"status": "deployed", "model_id": model_id}
    except Exception as e:
        logger.error(f"Failed to deploy model: {e}")
        raise HTTPException(status_code=500, detail=str(e))
