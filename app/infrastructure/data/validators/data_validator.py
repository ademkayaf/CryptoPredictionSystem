"""Data validation utilities."""

from typing import Any, List, Optional
import pandas as pd
import numpy as np

from app.core.logging_config import get_logger
from app.core.exceptions import DataValidationError

logger = get_logger(__name__)


class DataValidator:
    """Data validation utilities."""

    @staticmethod
    def validate_price_data(df: pd.DataFrame, required_columns: Optional[List[str]] = None) -> bool:
        """
        Validate price data DataFrame.
        
        Args:
            df: DataFrame to validate
            required_columns: List of required columns (default: ['close'])
            
        Returns:
            True if valid
            
        Raises:
            DataValidationError: If validation fails
        """
        if required_columns is None:
            required_columns = ['close']
        
        # Check if DataFrame is empty
        if df.empty:
            raise DataValidationError("DataFrame is empty")
        
        # Check required columns
        missing_cols = [col for col in required_columns if col not in df.columns]
        if missing_cols:
            raise DataValidationError(f"Missing required columns: {missing_cols}")
        
        # Check for negative prices
        if 'close' in df.columns:
            if (df['close'] < 0).any():
                raise DataValidationError("Negative prices found in 'close' column")
        
        # Check for infinite values
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        for col in numeric_cols:
            if np.isinf(df[col]).any():
                raise DataValidationError(f"Infinite values found in column: {col}")
        
        return True

    @staticmethod
    def validate_features(features: Any, min_features: int = 1) -> bool:
        """
        Validate feature data.
        
        Args:
            features: Feature data (array, list, or dict)
            min_features: Minimum number of features required
            
        Returns:
            True if valid
            
        Raises:
            DataValidationError: If validation fails
        """
        if features is None:
            raise DataValidationError("Features are None")
        
        if isinstance(features, (list, np.ndarray)):
            if len(features) < min_features:
                raise DataValidationError(f"Not enough features: {len(features)} < {min_features}")
        
        elif isinstance(features, dict):
            if len(features) < min_features:
                raise DataValidationError(f"Not enough features: {len(features)} < {min_features}")
        
        elif isinstance(features, pd.DataFrame):
            if len(features.columns) < min_features:
                raise DataValidationError(f"Not enough features: {len(features.columns)} < {min_features}")
        
        else:
            raise DataValidationError(f"Unsupported feature type: {type(features)}")
        
        return True

    @staticmethod
    def check_data_quality(df: pd.DataFrame, max_missing_ratio: float = 0.5) -> Dict[str, Any]:
        """
        Check data quality metrics.
        
        Args:
            df: DataFrame to check
            max_missing_ratio: Maximum allowed ratio of missing values
            
        Returns:
            Dictionary with quality metrics
        """
        quality = {
            "total_rows": len(df),
            "total_columns": len(df.columns),
            "missing_ratio": df.isnull().sum().sum() / (len(df) * len(df.columns)),
            "duplicate_rows": df.duplicated().sum(),
            "is_valid": True
        }
        
        if quality["missing_ratio"] > max_missing_ratio:
            quality["is_valid"] = False
            logger.warning(f"High missing ratio: {quality['missing_ratio']:.2%}")
        
        return quality
