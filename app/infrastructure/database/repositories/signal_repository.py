"""Signal repository implementation."""

from typing import List, Optional
from datetime import datetime
from sqlalchemy.orm import Session
from sqlalchemy import desc

from app.domain.models.signal import Signal
from app.domain.interfaces.repository import IRepository
from app.infrastructure.database.models import SignalModel
from app.domain.enums import SignalType


class SignalRepository(IRepository[Signal]):
    """Repository for signal operations."""

    def __init__(self, db: Session):
        self.db = db

    def create(self, entity: Signal) -> Signal:
        """Create a new signal."""
        db_signal = SignalModel(
            symbol=entity.symbol,
            signal_type=entity.signal_type,
            price=entity.price,
            timestamp=entity.timestamp,
            source=entity.source,
            confidence=entity.confidence,
            metadata=entity.metadata
        )
        self.db.add(db_signal)
        self.db.commit()
        self.db.refresh(db_signal)
        return self._to_domain(db_signal)

    def get_by_id(self, entity_id: str) -> Optional[Signal]:
        """Get signal by ID."""
        db_signal = self.db.query(SignalModel).filter(SignalModel.id == entity_id).first()
        return self._to_domain(db_signal) if db_signal else None

    def get_all(self, skip: int = 0, limit: int = 100) -> List[Signal]:
        """Get all signals with pagination."""
        db_signals = self.db.query(SignalModel).order_by(desc(SignalModel.timestamp)).offset(skip).limit(limit).all()
        return [self._to_domain(s) for s in db_signals]

    def get_by_symbol(self, symbol: str, limit: int = 100) -> List[Signal]:
        """Get signals by symbol."""
        db_signals = self.db.query(SignalModel).filter(
            SignalModel.symbol == symbol
        ).order_by(desc(SignalModel.timestamp)).limit(limit).all()
        return [self._to_domain(s) for s in db_signals]

    def update(self, entity: Signal) -> Signal:
        """Update a signal."""
        db_signal = self.db.query(SignalModel).filter(SignalModel.id == entity.id).first()
        if not db_signal:
            raise ValueError(f"Signal with id {entity.id} not found")
        
        db_signal.symbol = entity.symbol
        db_signal.signal_type = entity.signal_type
        db_signal.price = entity.price
        db_signal.confidence = entity.confidence
        db_signal.metadata = entity.metadata
        
        self.db.commit()
        self.db.refresh(db_signal)
        return self._to_domain(db_signal)

    def delete(self, entity_id: str) -> bool:
        """Delete a signal by ID."""
        db_signal = self.db.query(SignalModel).filter(SignalModel.id == entity_id).first()
        if not db_signal:
            return False
        
        self.db.delete(db_signal)
        self.db.commit()
        return True

    def count(self) -> int:
        """Get total count of signals."""
        return self.db.query(SignalModel).count()

    def _to_domain(self, db_signal: SignalModel) -> Signal:
        """Convert database model to domain model."""
        return Signal(
            symbol=db_signal.symbol,
            signal_type=db_signal.signal_type,
            price=db_signal.price,
            timestamp=db_signal.timestamp,
            source=db_signal.source,
            confidence=db_signal.confidence,
            metadata=db_signal.metadata
        )
