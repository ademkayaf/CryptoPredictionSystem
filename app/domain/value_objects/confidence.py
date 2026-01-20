"""Confidence value object."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Confidence:
    """Confidence value object - immutable."""
    
    value: float
    
    def __post_init__(self):
        """Validate confidence value."""
        if not (0.0 <= self.value <= 1.0):
            raise ValueError("Confidence must be between 0.0 and 1.0")
    
    def __float__(self) -> float:
        """Convert to float."""
        return self.value
    
    def __str__(self) -> str:
        """String representation."""
        return f"{self.value:.2%}"
    
    def is_high(self, threshold: float = 0.7) -> bool:
        """Check if confidence is high."""
        return self.value >= threshold
    
    def is_low(self, threshold: float = 0.3) -> bool:
        """Check if confidence is low."""
        return self.value <= threshold
