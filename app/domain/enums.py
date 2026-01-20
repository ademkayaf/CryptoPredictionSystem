"""Domain enumerations."""

from enum import Enum


class ModelType(str, Enum):
    """ML Model types."""
    LSTM = "lstm"
    XGBOOST = "xgboost"
    RANDOM_FOREST = "random_forest"
    LIGHTGBM = "lightgbm"
    PROPHET = "prophet"
    TRANSFORMER = "transformer"


class SignalType(str, Enum):
    """Trading signal types."""
    BUY = "buy"
    SELL = "sell"
    HOLD = "hold"


class PredictionDirection(str, Enum):
    """Prediction direction."""
    UP = "up"
    DOWN = "down"
    NEUTRAL = "neutral"


class ModelStatus(str, Enum):
    """Model status."""
    TRAINING = "training"
    ACTIVE = "active"
    INACTIVE = "inactive"
    ARCHIVED = "archived"
    FAILED = "failed"


class TrainingJobStatus(str, Enum):
    """Training job status."""
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"


class EnsembleMethod(str, Enum):
    """Ensemble prediction methods."""
    WEIGHTED_AVERAGE = "weighted_average"
    VOTING = "voting"
    STACKING = "stacking"
    ADAPTIVE = "adaptive"
