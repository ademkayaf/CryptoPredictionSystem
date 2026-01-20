"""Prediction repository implementation."""

from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import desc

from app.domain.models.prediction import Prediction
from app.domain.interfaces.repository import IRepository
from app.infrastructure.database.models import PredictionModel


class PredictionRepository(IRepository[Prediction]):
    """Repository for prediction operations."""

    def __init__(self, db: Session):
        self.db = db

    def create(self, entity: Prediction) -> Prediction:
        """Create a new prediction."""
        # Get model_id from model_metadata table
        from app.infrastructure.database.models import ModelMetadataModel
        db_model = self.db.query(ModelMetadataModel).filter(
            ModelMetadataModel.model_id == entity.model_type.value
        ).first()
        
        if not db_model:
            raise ValueError(f"Model not found for type {entity.model_type}")
        
        db_prediction = PredictionModel(
            symbol=entity.symbol,
            model_id=db_model.id,
            model_type=entity.model_type,
            direction=entity.direction,
            confidence=entity.confidence,
            predicted_price=entity.predicted_price,
            timestamp=entity.timestamp,
            model_version=entity.model_version,
            metadata=entity.metadata
        )
        self.db.add(db_prediction)
        self.db.commit()
        self.db.refresh(db_prediction)
        return self._to_domain(db_prediction)

    def get_by_id(self, entity_id: str) -> Optional[Prediction]:
        """Get prediction by ID."""
        db_prediction = self.db.query(PredictionModel).filter(
            PredictionModel.id == entity_id
        ).first()
        return self._to_domain(db_prediction) if db_prediction else None

    def get_all(self, skip: int = 0, limit: int = 100) -> List[Prediction]:
        """Get all predictions with pagination."""
        db_predictions = self.db.query(PredictionModel).order_by(
            desc(PredictionModel.timestamp)
        ).offset(skip).limit(limit).all()
        return [self._to_domain(p) for p in db_predictions]

    def get_by_symbol(self, symbol: str, limit: int = 100) -> List[Prediction]:
        """Get predictions by symbol."""
        db_predictions = self.db.query(PredictionModel).filter(
            PredictionModel.symbol == symbol
        ).order_by(desc(PredictionModel.timestamp)).limit(limit).all()
        return [self._to_domain(p) for p in db_predictions]

    def update(self, entity: Prediction) -> Prediction:
        """Update a prediction."""
        db_prediction = self.db.query(PredictionModel).filter(
            PredictionModel.id == entity.id
        ).first()
        if not db_prediction:
            raise ValueError(f"Prediction with id {entity.id} not found")
        
        db_prediction.confidence = entity.confidence
        db_prediction.predicted_price = entity.predicted_price
        db_prediction.metadata = entity.metadata
        
        self.db.commit()
        self.db.refresh(db_prediction)
        return self._to_domain(db_prediction)

    def delete(self, entity_id: str) -> bool:
        """Delete a prediction by ID."""
        db_prediction = self.db.query(PredictionModel).filter(
            PredictionModel.id == entity_id
        ).first()
        if not db_prediction:
            return False
        
        self.db.delete(db_prediction)
        self.db.commit()
        return True

    def count(self) -> int:
        """Get total count of predictions."""
        return self.db.query(PredictionModel).count()

    def _to_domain(self, db_prediction: PredictionModel) -> Prediction:
        """Convert database model to domain model."""
        return Prediction(
            symbol=db_prediction.symbol,
            model_type=db_prediction.model_type,
            direction=db_prediction.direction,
            confidence=db_prediction.confidence,
            predicted_price=db_prediction.predicted_price,
            timestamp=db_prediction.timestamp,
            model_version=db_prediction.model_version,
            metadata=db_prediction.metadata
        )
