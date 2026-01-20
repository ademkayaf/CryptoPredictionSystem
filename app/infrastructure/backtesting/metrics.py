"""Backtesting metrics calculation."""

from typing import List, Dict, Any
import numpy as np


class BacktestMetrics:
    """Metrics calculator for backtest results."""

    @staticmethod
    def calculate_metrics(results: Dict[str, Any]) -> Dict[str, float]:
        """
        Calculate performance metrics from backtest results.
        
        Args:
            results: Backtest results dictionary
            
        Returns:
            Dictionary of calculated metrics
        """
        equity_curve = results.get("equity_curve", [])
        if len(equity_curve) < 2:
            return {}
        
        equity_array = np.array(equity_curve)
        returns = np.diff(equity_array) / equity_array[:-1]
        
        # Calculate metrics
        total_return = results.get("total_return", 0.0)
        sharpe_ratio = BacktestMetrics._calculate_sharpe_ratio(returns)
        max_drawdown = BacktestMetrics._calculate_max_drawdown(equity_array)
        
        return {
            "total_return": total_return,
            "sharpe_ratio": sharpe_ratio,
            "max_drawdown": max_drawdown,
            "total_trades": results.get("total_trades", 0)
        }

    @staticmethod
    def _calculate_sharpe_ratio(returns: np.ndarray, risk_free_rate: float = 0.0) -> float:
        """Calculate Sharpe ratio."""
        if len(returns) == 0 or np.std(returns) == 0:
            return 0.0
        
        excess_returns = returns - risk_free_rate
        return float(np.mean(excess_returns) / np.std(returns) * np.sqrt(252))  # Annualized

    @staticmethod
    def _calculate_max_drawdown(equity_curve: np.ndarray) -> float:
        """Calculate maximum drawdown."""
        if len(equity_curve) == 0:
            return 0.0
        
        peak = np.maximum.accumulate(equity_curve)
        drawdown = (equity_curve - peak) / peak
        return float(np.min(drawdown))
