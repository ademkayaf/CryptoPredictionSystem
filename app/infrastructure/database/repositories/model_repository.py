"""Model metadata repository implementation."""

from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import desc

from app.domain.models.model_metadata import ModelMetadata
from app.domain.interfaces.repository import IRepository
from app.infrastructure.database.models import ModelMetadataModel
from app.domain.enums import ModelType, ModelStatus


class ModelRepository(IRepository[ModelMetadata]):
    """Repository for model metadata operations."""

    def __init__(self, db: Session):
        self.db = db

    def create(self, entity: ModelMetadata) -> ModelMetadata:
        """Create a new model metadata."""
        db_model = ModelMetadataModel(
            model_id=entity.model_id,
            model_type=entity.model_type,
            version=entity.version,
            status=entity.status,
            created_at=entity.created_at,
            performance_metrics=entity.performance_metrics,
            hyperparameters=entity.hyperparameters,
            training_data_hash=entity.training_data_hash,
            file_path=entity.file_path,
            is_active=entity.is_active,
            weight=entity.weight,
            metadata=entity.metadata
        )
        self.db.add(db_model)
        self.db.commit()
        self.db.refresh(db_model)
        return self._to_domain(db_model)

    def get_by_id(self, entity_id: str) -> Optional[ModelMetadata]:
        """Get model by ID."""
        db_model = self.db.query(ModelMetadataModel).filter(
            ModelMetadataModel.id == entity_id
        ).first()
        return self._to_domain(db_model) if db_model else None

    def get_by_model_id(self, model_id: str) -> Optional[ModelMetadata]:
        """Get model by model_id."""
        db_model = self.db.query(ModelMetadataModel).filter(
            ModelMetadataModel.model_id == model_id
        ).first()
        return self._to_domain(db_model) if db_model else None

    def get_active_models(self, model_type: Optional[ModelType] = None) -> List[ModelMetadata]:
        """Get all active models, optionally filtered by type."""
        query = self.db.query(ModelMetadataModel).filter(ModelMetadataModel.is_active == True)
        if model_type:
            query = query.filter(ModelMetadataModel.model_type == model_type)
        db_models = query.order_by(desc(ModelMetadataModel.created_at)).all()
        return [self._to_domain(m) for m in db_models]

    def get_all(self, skip: int = 0, limit: int = 100) -> List[ModelMetadata]:
        """Get all models with pagination."""
        db_models = self.db.query(ModelMetadataModel).order_by(
            desc(ModelMetadataModel.created_at)
        ).offset(skip).limit(limit).all()
        return [self._to_domain(m) for m in db_models]

    def update(self, entity: ModelMetadata) -> ModelMetadata:
        """Update model metadata."""
        db_model = self.db.query(ModelMetadataModel).filter(
            ModelMetadataModel.model_id == entity.model_id
        ).first()
        if not db_model:
            raise ValueError(f"Model with id {entity.model_id} not found")
        
        db_model.status = entity.status
        db_model.performance_metrics = entity.performance_metrics
        db_model.is_active = entity.is_active
        db_model.weight = entity.weight
        db_model.metadata = entity.metadata
        
        self.db.commit()
        self.db.refresh(db_model)
        return self._to_domain(db_model)

    def delete(self, entity_id: str) -> bool:
        """Delete a model by ID."""
        db_model = self.db.query(ModelMetadataModel).filter(ModelMetadataModel.id == entity_id).first()
        if not db_model:
            return False
        
        self.db.delete(db_model)
        self.db.commit()
        return True

    def count(self) -> int:
        """Get total count of models."""
        return self.db.query(ModelMetadataModel).count()

    def _to_domain(self, db_model: ModelMetadataModel) -> ModelMetadata:
        """Convert database model to domain model."""
        return ModelMetadata(
            model_id=db_model.model_id,
            model_type=db_model.model_type,
            version=db_model.version,
            status=db_model.status,
            created_at=db_model.created_at,
            performance_metrics=db_model.performance_metrics,
            hyperparameters=db_model.hyperparameters,
            training_data_hash=db_model.training_data_hash,
            file_path=db_model.file_path,
            is_active=db_model.is_active,
            weight=db_model.weight,
            metadata=db_model.metadata
        )
