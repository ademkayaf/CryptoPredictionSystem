"""Binance data collector."""

from typing import Optional, Dict, Any
from datetime import datetime, timedelta
import pandas as pd

from app.core.logging_config import get_logger
from app.core.exceptions import DataCollectionError, ExternalAPIException
from app.core.security import get_binance_credentials

logger = get_logger(__name__)


class BinanceCollector:
    """Collector for Binance market data."""

    def __init__(self):
        """Initialize Binance collector."""
        self.api_key, self.api_secret = get_binance_credentials()
        self.base_url = "https://api.binance.com/api/v3"
        if not self.api_key:
            logger.warning("Binance API credentials not configured")

    def get_klines(
        self,
        symbol: str,
        interval: str = "1h",
        limit: int = 500,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None
    ) -> pd.DataFrame:
        """
        Get kline/candlestick data from Binance.
        
        Args:
            symbol: Trading pair symbol (e.g., 'BTCUSDT')
            interval: Kline interval (1m, 5m, 1h, 1d, etc.)
            limit: Number of klines to retrieve
            start_time: Start time (optional)
            end_time: End time (optional)
            
        Returns:
            DataFrame with OHLCV data
            
        Raises:
            DataCollectionError: If data collection fails
        """
        try:
            import requests
            
            params = {
                "symbol": symbol,
                "interval": interval,
                "limit": limit
            }
            
            if start_time:
                params["startTime"] = int(start_time.timestamp() * 1000)
            if end_time:
                params["endTime"] = int(end_time.timestamp() * 1000)
            
            response = requests.get(f"{self.base_url}/klines", params=params, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            
            # Convert to DataFrame
            df = pd.DataFrame(data, columns=[
                'timestamp', 'open', 'high', 'low', 'close', 'volume',
                'close_time', 'quote_volume', 'trades', 'taker_buy_base',
                'taker_buy_quote', 'ignore'
            ])
            
            # Convert types
            df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms')
            numeric_cols = ['open', 'high', 'low', 'close', 'volume', 'quote_volume']
            for col in numeric_cols:
                df[col] = pd.to_numeric(df[col], errors='coerce')
            
            df = df.set_index('timestamp')
            df = df[['open', 'high', 'low', 'close', 'volume']]
            
            logger.info(f"Collected {len(df)} klines for {symbol}")
            return df
            
        except requests.exceptions.RequestException as e:
            logger.error(f"Failed to collect Binance data: {e}")
            raise ExternalAPIException(f"Binance API error: {e}")
        except Exception as e:
            logger.error(f"Unexpected error collecting data: {e}")
            raise DataCollectionError(f"Data collection failed: {e}")

    def get_recent_data(self, symbol: str, hours: int = 24) -> pd.DataFrame:
        """
        Get recent kline data.
        
        Args:
            symbol: Trading pair symbol
            hours: Number of hours of data to retrieve
            
        Returns:
            DataFrame with OHLCV data
        """
        end_time = datetime.utcnow()
        start_time = end_time - timedelta(hours=hours)
        
        return self.get_klines(symbol, interval="1h", start_time=start_time, end_time=end_time)
