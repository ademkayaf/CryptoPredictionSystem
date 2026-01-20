"""Data collection service - orchestrates data collection from multiple sources."""

from typing import List, Optional
from datetime import datetime, timedelta
import pandas as pd

from app.infrastructure.data.collectors.binance_collector import BinanceCollector
from app.infrastructure.data.collectors.tradingview_collector import TradingViewCollector
from app.domain.models.signal import Signal
from app.core.logging_config import get_logger

logger = get_logger(__name__)


class DataCollectionService:
    """Service for collecting data from multiple sources."""

    def __init__(self):
        """Initialize data collection service."""
        self.binance_collector = BinanceCollector()
        self.tradingview_collector = TradingViewCollector()

    def collect_market_data(
        self,
        symbol: str,
        hours: int = 24,
        interval: str = "1h"
    ) -> pd.DataFrame:
        """
        Collect market data from Binance.
        
        Args:
            symbol: Trading symbol
            hours: Number of hours of data
            interval: Data interval
            
        Returns:
            DataFrame with market data
        """
        logger.info(f"Collecting market data for {symbol}")
        return self.binance_collector.get_recent_data(symbol, hours)

    def collect_signals(
        self,
        symbol: Optional[str] = None,
        limit: int = 100
    ) -> List[Signal]:
        """
        Collect signals from TradingView.
        
        Args:
            symbol: Optional symbol filter
            limit: Maximum number of signals
            
        Returns:
            List of signals
        """
        logger.info("Collecting signals from TradingView")
        return self.tradingview_collector.collect_signals(symbol, limit)
