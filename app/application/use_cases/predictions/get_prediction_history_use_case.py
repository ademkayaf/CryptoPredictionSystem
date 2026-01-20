"""Get prediction history use case."""

from typing import List
from app.domain.interfaces.repository import IRepository
from app.domain.models.prediction import Prediction
from app.application.dto.prediction_dto import GetPredictionHistoryRequest
from app.core.logging_config import get_logger

logger = get_logger(__name__)


class GetPredictionHistoryUseCase:
    """Use case for getting prediction history."""

    def __init__(self, prediction_repository: IRepository[Prediction]):
        """
        Initialize use case.
        
        Args:
            prediction_repository: Prediction repository interface
        """
        self._prediction_repository = prediction_repository

    def execute(self, request: GetPredictionHistoryRequest) -> List[Prediction]:
        """
        Execute the use case.
        
        Args:
            request: Get prediction history request
            
        Returns:
            List of predictions
        """
        logger.info(f"Getting prediction history for symbol: {request.symbol}")
        
        if request.symbol:
            # Get predictions by symbol (if repository supports it)
            if hasattr(self._prediction_repository, 'get_by_symbol'):
                return self._prediction_repository.get_by_symbol(request.symbol, request.limit)
            else:
                # Fallback: get all and filter
                all_predictions = self._prediction_repository.get_all(request.skip, request.limit)
                return [p for p in all_predictions if p.symbol == request.symbol]
        else:
            return self._prediction_repository.get_all(request.skip, request.limit)
