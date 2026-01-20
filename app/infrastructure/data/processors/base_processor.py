"""Base data processor implementation."""

from abc import ABC, abstractmethod
from typing import Any, Dict, Optional, Tuple

from app.domain.interfaces.data_processor import IDataProcessor


class BaseDataProcessor(IDataProcessor, ABC):
    """Base class for data processors."""

    @abstractmethod
    def process(self, raw_data: Any) -> Any:
        """Process raw data into features."""
        pass

    @abstractmethod
    def validate(self, data: Any) -> bool:
        """Validate data quality."""
        pass

    @abstractmethod
    def extract_features(self, data: Any) -> Dict[str, Any]:
        """Extract features from data."""
        pass

    def split_data(
        self,
        data: Any,
        train_ratio: float = 0.8,
        val_ratio: Optional[float] = None
    ) -> Tuple[Any, Any, Optional[Any]]:
        """
        Split data into train/validation/test sets.
        
        Default implementation - can be overridden.
        """
        import numpy as np
        
        if isinstance(data, dict):
            # Handle dictionary data
            total_len = len(next(iter(data.values())))
            train_len = int(total_len * train_ratio)
            
            train_data = {k: v[:train_len] for k, v in data.items()}
            test_data = {k: v[train_len:] for k, v in data.items()}
            
            val_data = None
            if val_ratio:
                val_len = int(total_len * val_ratio)
                val_data = {k: v[train_len:train_len+val_len] for k, v in data.items()}
                test_data = {k: v[train_len+val_len:] for k, v in data.items()}
            
            return train_data, test_data, val_data
        else:
            # Handle array-like data
            data_array = np.array(data)
            total_len = len(data_array)
            train_len = int(total_len * train_ratio)
            
            train_data = data_array[:train_len]
            test_data = data_array[train_len:]
            
            val_data = None
            if val_ratio:
                val_len = int(total_len * val_ratio)
                val_data = data_array[train_len:train_len+val_len]
                test_data = data_array[train_len+val_len:]
            
            return train_data, test_data, val_data
