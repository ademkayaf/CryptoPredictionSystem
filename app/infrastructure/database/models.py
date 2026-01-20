"""SQLAlchemy database models."""

from sqlalchemy import Column, String, Float, DateTime, Boolean, Integer, Text, JSON, ForeignKey, Enum as SQLEnum
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from datetime import datetime
import uuid

from app.infrastructure.database.base import Base
from app.domain.enums import ModelType, ModelStatus, SignalType, PredictionDirection, TrainingJobStatus


class SignalModel(Base):
    """TradingView signal database model."""
    __tablename__ = "signals"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    symbol = Column(String(50), nullable=False, index=True)
    signal_type = Column(SQLEnum(SignalType), nullable=False)
    price = Column(Float, nullable=False)
    timestamp = Column(DateTime, nullable=False, default=datetime.utcnow, index=True)
    source = Column(String(100), nullable=False)
    confidence = Column(Float, nullable=True)
    metadata = Column(JSON, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<SignalModel(id={self.id}, symbol={self.symbol}, type={self.signal_type})>"


class ModelMetadataModel(Base):
    """Model metadata database model."""
    __tablename__ = "model_metadata"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    model_id = Column(String(100), unique=True, nullable=False, index=True)
    model_type = Column(SQLEnum(ModelType), nullable=False, index=True)
    version = Column(String(50), nullable=False)
    status = Column(SQLEnum(ModelStatus), nullable=False, default=ModelStatus.TRAINING)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    performance_metrics = Column(JSON, nullable=False, default=dict)
    hyperparameters = Column(JSON, nullable=False, default=dict)
    training_data_hash = Column(String(64), nullable=True)
    file_path = Column(String(500), nullable=True)
    is_active = Column(Boolean, default=False, index=True)
    weight = Column(Float, default=1.0)
    metadata = Column(JSON, nullable=True)

    # Relationships
    predictions = relationship("PredictionModel", back_populates="model")
    performance_records = relationship("ModelPerformanceModel", back_populates="model")

    def __repr__(self):
        return f"<ModelMetadataModel(id={self.id}, model_id={self.model_id}, type={self.model_type})>"


class PredictionModel(Base):
    """Prediction database model."""
    __tablename__ = "predictions"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    symbol = Column(String(50), nullable=False, index=True)
    model_id = Column(UUID(as_uuid=True), ForeignKey("model_metadata.id"), nullable=False)
    model_type = Column(SQLEnum(ModelType), nullable=False, index=True)
    direction = Column(SQLEnum(PredictionDirection), nullable=False)
    confidence = Column(Float, nullable=False)
    predicted_price = Column(Float, nullable=True)
    timestamp = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)
    model_version = Column(String(50), nullable=True)
    metadata = Column(JSON, nullable=True)

    # Relationships
    model = relationship("ModelMetadataModel", back_populates="predictions")

    def __repr__(self):
        return f"<PredictionModel(id={self.id}, symbol={self.symbol}, direction={self.direction})>"


class ModelPerformanceModel(Base):
    """Model performance metrics database model."""
    __tablename__ = "model_performance"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    model_id = Column(UUID(as_uuid=True), ForeignKey("model_metadata.id"), nullable=False)
    metric_name = Column(String(100), nullable=False)
    metric_value = Column(Float, nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)
    metadata = Column(JSON, nullable=True)

    # Relationships
    model = relationship("ModelMetadataModel", back_populates="performance_records")

    def __repr__(self):
        return f"<ModelPerformanceModel(id={self.id}, model_id={self.model_id}, metric={self.metric_name})>"


class TrainingJobModel(Base):
    """Training job database model."""
    __tablename__ = "training_jobs"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    job_id = Column(String(100), unique=True, nullable=False, index=True)
    model_type = Column(SQLEnum(ModelType), nullable=False)
    status = Column(SQLEnum(TrainingJobStatus), nullable=False, default=TrainingJobStatus.PENDING)
    started_at = Column(DateTime, nullable=True)
    completed_at = Column(DateTime, nullable=True)
    error_message = Column(Text, nullable=True)
    hyperparameters = Column(JSON, nullable=True)
    result_model_id = Column(UUID(as_uuid=True), ForeignKey("model_metadata.id"), nullable=True)
    metadata = Column(JSON, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    def __repr__(self):
        return f"<TrainingJobModel(id={self.id}, job_id={self.job_id}, status={self.status})>"
