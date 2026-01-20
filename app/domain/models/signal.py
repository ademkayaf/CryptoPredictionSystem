"""Signal domain model."""

from dataclasses import dataclass
from datetime import datetime
from typing import Optional

from app.domain.enums import SignalType


@dataclass
class Signal:
    """Trading signal domain model."""
    symbol: str
    signal_type: SignalType
    price: float
    timestamp: datetime
    source: str
    confidence: Optional[float] = None
    metadata: Optional[dict] = None

    def __post_init__(self):
        """Validate signal data."""
        if self.confidence is not None and not (0.0 <= self.confidence <= 1.0):
            raise ValueError("Confidence must be between 0.0 and 1.0")
