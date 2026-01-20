"""Create prediction use case."""

from app.domain.interfaces.prediction_engine import IPredictionEngine
from app.domain.interfaces.repository import IRepository
from app.domain.interfaces.adaptive_behavior import IAdaptiveBehaviorService
from app.domain.models.prediction import Prediction
from app.domain.models.trading_signal import TradingSignal
from app.application.dto.prediction_dto import CreatePredictionRequest, PredictionResponse
from app.core.logging_config import get_logger

logger = get_logger(__name__)


class CreatePredictionUseCase:
    """Use case for creating predictions."""

    def __init__(
        self,
        prediction_engine: IPredictionEngine,
        prediction_repository: IRepository[Prediction],
        adaptive_service: IAdaptiveBehaviorService
    ):
        """
        Initialize use case.
        
        Args:
            prediction_engine: Prediction engine interface
            prediction_repository: Prediction repository interface
            adaptive_service: Adaptive behavior service interface
        """
        self._prediction_engine = prediction_engine
        self._prediction_repository = prediction_repository
        self._adaptive_service = adaptive_service

    def execute(self, request: CreatePredictionRequest) -> PredictionResponse:
        """
        Execute the use case.
        
        Args:
            request: Create prediction request
            
        Returns:
            Prediction response
        """
        logger.info(f"Creating prediction for {request.symbol}")
        
        # Update model weights if adaptive behavior is enabled
        if request.use_ensemble:
            self._adaptive_service.update_model_weights()
        
        # Generate prediction
        signal = self._prediction_engine.predict(
            request.symbol,
            request.features,
            request.model_types,
            request.use_ensemble
        )
        
        # Save prediction to database
        try:
            # Convert TradingSignal to Prediction for storage
            if signal.contributing_predictions:
                for pred in signal.contributing_predictions:
                    self._prediction_repository.create(pred)
        except Exception as e:
            logger.warning(f"Failed to save prediction to database: {e}")
        
        # Convert to response
        return PredictionResponse(
            symbol=signal.symbol,
            signal_type=signal.signal_type,
            confidence=signal.confidence,
            predicted_direction=signal.predicted_direction,
            predicted_price=signal.predicted_price,
            timestamp=signal.timestamp,
            ensemble_method=signal.ensemble_method,
            contributing_predictions=signal.contributing_predictions
        )
