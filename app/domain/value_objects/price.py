"""Price value object."""

from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class Price:
    """Price value object - immutable."""
    
    value: float
    currency: str = "USDT"
    
    def __post_init__(self):
        """Validate price value."""
        if self.value < 0:
            raise ValueError("Price cannot be negative")
    
    def __float__(self) -> float:
        """Convert to float."""
        return self.value
    
    def __str__(self) -> str:
        """String representation."""
        return f"{self.value:.2f} {self.currency}"
    
    def __add__(self, other: "Price") -> "Price":
        """Add two prices."""
        if self.currency != other.currency:
            raise ValueError("Cannot add prices with different currencies")
        return Price(self.value + other.value, self.currency)
    
    def __sub__(self, other: "Price") -> "Price":
        """Subtract two prices."""
        if self.currency != other.currency:
            raise ValueError("Cannot subtract prices with different currencies")
        return Price(self.value - other.value, self.currency)
    
    def __mul__(self, multiplier: float) -> "Price":
        """Multiply price by a scalar."""
        return Price(self.value * multiplier, self.currency)
    
    def __truediv__(self, divisor: float) -> "Price":
        """Divide price by a scalar."""
        if divisor == 0:
            raise ValueError("Cannot divide by zero")
        return Price(self.value / divisor, self.currency)
    
    def percentage_change(self, other: "Price") -> float:
        """Calculate percentage change from another price."""
        if self.currency != other.currency:
            raise ValueError("Cannot compare prices with different currencies")
        if other.value == 0:
            return 0.0
        return ((self.value - other.value) / other.value) * 100
