"""Advanced data processor with feature engineering."""

from typing import Any, Dict, Optional, Tuple
import pandas as pd
import numpy as np

from app.infrastructure.data.processors.base_processor import BaseDataProcessor
from app.infrastructure.data.processors.feature_engineering import FeatureEngineer
from app.core.logging_config import get_logger
from app.core.exceptions import DataValidationError

logger = get_logger(__name__)


class AdvancedDataProcessor(BaseDataProcessor):
    """Advanced data processor with feature engineering capabilities."""

    def __init__(self, use_technical_indicators: bool = True, normalize: bool = True):
        """
        Initialize advanced data processor.
        
        Args:
            use_technical_indicators: Whether to calculate technical indicators
            normalize: Whether to normalize features
        """
        self.use_technical_indicators = use_technical_indicators
        self.normalize = normalize
        self.feature_engineer = FeatureEngineer()

    def process(self, raw_data: Any) -> Any:
        """
        Process raw data into features.
        
        Args:
            raw_data: Raw input data (DataFrame, dict, or array)
            
        Returns:
            Processed features
        """
        logger.debug("Processing raw data")
        
        # Convert to DataFrame if needed
        if isinstance(raw_data, dict):
            df = pd.DataFrame(raw_data)
        elif isinstance(raw_data, np.ndarray):
            df = pd.DataFrame(raw_data, columns=[f'feature_{i}' for i in range(raw_data.shape[1])])
        elif isinstance(raw_data, pd.DataFrame):
            df = raw_data.copy()
        else:
            raise ValueError(f"Unsupported data type: {type(raw_data)}")
        
        # Validate data
        if not self.validate(df):
            raise DataValidationError("Data validation failed")
        
        # Add technical indicators
        if self.use_technical_indicators and 'close' in df.columns:
            df = self.feature_engineer.calculate_technical_indicators(df)
        
        # Create time features
        if isinstance(df.index, pd.DatetimeIndex):
            df = self.feature_engineer.create_time_features(df)
        
        # Create lag features
        if 'close' in df.columns:
            df = self.feature_engineer.create_lag_features(
                df,
                columns=['close', 'volume'] if 'volume' in df.columns else ['close'],
                lags=[1, 2, 3, 5, 10]
            )
        
        # Normalize features
        if self.normalize:
            numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
            df = self.feature_engineer.normalize_features(df, numeric_cols)
        
        # Fill NaN values
        df = df.fillna(method='bfill').fillna(0)
        
        logger.debug(f"Data processing completed. Shape: {df.shape}")
        return df

    def validate(self, data: Any) -> bool:
        """
        Validate data quality.
        
        Args:
            data: Data to validate
            
        Returns:
            True if data is valid
        """
        if data is None:
            return False
        
        if isinstance(data, pd.DataFrame):
            # Check for empty DataFrame
            if data.empty:
                logger.warning("DataFrame is empty")
                return False
            
            # Check for required columns (at least one numeric column)
            numeric_cols = data.select_dtypes(include=[np.number]).columns
            if len(numeric_cols) == 0:
                logger.warning("No numeric columns found")
                return False
            
            # Check for too many NaN values
            nan_ratio = data.isnull().sum().sum() / (len(data) * len(data.columns))
            if nan_ratio > 0.5:
                logger.warning(f"Too many NaN values: {nan_ratio:.2%}")
                return False
        
        return True

    def extract_features(self, data: Any) -> Dict[str, Any]:
        """
        Extract features from data.
        
        Args:
            data: Input data
            
        Returns:
            Dictionary of extracted features
        """
        if isinstance(data, pd.DataFrame):
            features = {}
            
            # Extract numeric features
            numeric_cols = data.select_dtypes(include=[np.number]).columns
            for col in numeric_cols:
                features[col] = data[col].values.tolist()
            
            # Extract statistics
            features['statistics'] = {
                'mean': data[numeric_cols].mean().to_dict(),
                'std': data[numeric_cols].std().to_dict(),
                'min': data[numeric_cols].min().to_dict(),
                'max': data[numeric_cols].max().to_dict()
            }
            
            return features
        else:
            return {"data": data}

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
        if isinstance(data, pd.DataFrame):
            total_len = len(data)
            train_len = int(total_len * train_ratio)
            
            train_data = data.iloc[:train_len]
            test_data = data.iloc[train_len:]
            
            val_data = None
            if val_ratio:
                val_len = int(total_len * val_ratio)
                val_data = data.iloc[train_len:train_len+val_len]
                test_data = data.iloc[train_len+val_len:]
            
            return train_data, test_data, val_data
        else:
            return super().split_data(data, train_ratio, val_ratio)
