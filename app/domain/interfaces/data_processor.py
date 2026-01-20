"""Data processor interface - contract for data processing."""

from abc import ABC, abstractmethod
from typing import Any, Dict, Optional, Tuple


class IDataProcessor(ABC):
    """Interface for data processors."""

    @abstractmethod
    def process(self, raw_data: Any) -> Any:
        """
        Process raw data into features.
        
        Args:
            raw_data: Raw input data
            
        Returns:
            Processed features
        """
        pass

    @abstractmethod
    def validate(self, data: Any) -> bool:
        """
        Validate data quality.
        
        Args:
            data: Data to validate
            
        Returns:
            True if data is valid
        """
        pass

    @abstractmethod
    def extract_features(self, data: Any) -> Dict[str, Any]:
        """
        Extract features from data.
        
        Args:
            data: Input data
            
        Returns:
            Dictionary of extracted features
        """
        pass

    @abstractmethod
    def split_data(
        self,
        data: Any,
        train_ratio: float = 0.8,
        val_ratio: Optional[float] = None
    ) -> Tuple[Any, Any, Optional[Any]]:
        """
        Split data into train/validation/test sets.
        
        Args:
            data: Input data
            train_ratio: Ratio for training set
            val_ratio: Optional ratio for validation set
            
        Returns:
            Tuple of (train, test, validation) data
        """
        pass
