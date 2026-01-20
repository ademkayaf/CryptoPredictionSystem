"""Custom exception classes for the application."""


class CryptoPredictionException(Exception):
    """Base exception for all application exceptions."""
    pass


class ModelException(CryptoPredictionException):
    """Exception related to model operations."""
    pass


class ModelNotFoundError(ModelException):
    """Raised when a model is not found."""
    pass


class ModelTrainingError(ModelException):
    """Raised when model training fails."""
    pass


class ModelPredictionError(ModelException):
    """Raised when model prediction fails."""
    pass


class DataException(CryptoPredictionException):
    """Exception related to data operations."""
    pass


class DataValidationError(DataException):
    """Raised when data validation fails."""
    pass


class DataCollectionError(DataException):
    """Raised when data collection fails."""
    pass


class PredictionException(CryptoPredictionException):
    """Exception related to prediction operations."""
    pass


class EnsembleException(PredictionException):
    """Raised when ensemble prediction fails."""
    pass


class DatabaseException(CryptoPredictionException):
    """Exception related to database operations."""
    pass


class CacheException(CryptoPredictionException):
    """Exception related to cache operations."""
    pass


class ExternalAPIException(CryptoPredictionException):
    """Exception related to external API calls."""
    pass


class ConfigurationError(CryptoPredictionException):
    """Raised when configuration is invalid."""
    pass
