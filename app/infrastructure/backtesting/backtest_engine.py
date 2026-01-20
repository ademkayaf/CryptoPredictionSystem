"""Backtesting engine for strategy testing."""

from typing import List, Dict, Any, Optional
from datetime import datetime
import pandas as pd
import numpy as np

from app.domain.models.trading_signal import TradingSignal
from app.infrastructure.ml.prediction.prediction_engine import PredictionEngine
from app.core.logging_config import get_logger

logger = get_logger(__name__)


class BacktestEngine:
    """Engine for backtesting trading strategies."""

    def __init__(self, initial_capital: float = 10000.0):
        """
        Initialize backtest engine.
        
        Args:
            initial_capital: Initial capital for backtesting
        """
        self.initial_capital = initial_capital
        self.prediction_engine = PredictionEngine()

    def run_backtest(
        self,
        data: pd.DataFrame,
        symbol: str,
        start_date: Optional[datetime] = None,
        end_date: Optional[datetime] = None
    ) -> Dict[str, Any]:
        """
        Run backtest on historical data.
        
        Args:
            data: Historical price data
            symbol: Trading symbol
            start_date: Start date for backtest
            end_date: End date for backtest
            
        Returns:
            Backtest results dictionary
        """
        logger.info(f"Running backtest for {symbol}")
        
        # Filter data by date range
        if start_date:
            data = data[data.index >= start_date]
        if end_date:
            data = data[data.index <= end_date]
        
        if len(data) == 0:
            raise ValueError("No data available for backtest period")
        
        # Initialize tracking variables
        capital = self.initial_capital
        position = 0  # 0 = no position, 1 = long, -1 = short
        trades = []
        equity_curve = [capital]
        
        # Run backtest
        for i in range(len(data)):
            current_price = data.iloc[i]['close']
            current_date = data.index[i]
            
            # Generate prediction (simplified - use historical features)
            features = self._extract_features(data.iloc[:i+1])
            
            try:
                signal = self.prediction_engine.predict(symbol, features)
                
                # Execute trade based on signal
                if signal.signal_type.value == "buy" and position <= 0:
                    # Buy
                    if position < 0:
                        # Close short position
                        capital += position * current_price
                    position = 1
                    trades.append({
                        "date": current_date,
                        "action": "buy",
                        "price": current_price,
                        "capital": capital
                    })
                elif signal.signal_type.value == "sell" and position >= 0:
                    # Sell
                    if position > 0:
                        # Close long position
                        capital += position * current_price
                    position = -1
                    trades.append({
                        "date": current_date,
                        "action": "sell",
                        "price": current_price,
                        "capital": capital
                    })
                
                # Update equity
                if position != 0:
                    current_equity = capital + position * current_price
                else:
                    current_equity = capital
                equity_curve.append(current_equity)
                
            except Exception as e:
                logger.warning(f"Prediction failed at {current_date}: {e}")
                continue
        
        # Calculate metrics
        final_equity = equity_curve[-1] if equity_curve else capital
        total_return = (final_equity - self.initial_capital) / self.initial_capital
        
        return {
            "initial_capital": self.initial_capital,
            "final_equity": final_equity,
            "total_return": total_return,
            "total_trades": len(trades),
            "trades": trades,
            "equity_curve": equity_curve
        }

    def _extract_features(self, data: pd.DataFrame) -> dict:
        """Extract features from historical data."""
        if len(data) == 0:
            return {}
        
        latest = data.iloc[-1]
        return {
            "close": float(latest.get('close', 0)),
            "volume": float(latest.get('volume', 0)),
            "high": float(latest.get('high', 0)),
            "low": float(latest.get('low', 0)),
            "open": float(latest.get('open', 0))
        }
