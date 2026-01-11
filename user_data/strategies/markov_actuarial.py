from freqtrade.strategy import IStrategy
import numpy as np
import pandas as pd
from hmmlearn import hmm
import talib.abstract as ta

class MarkovActuarial(IStrategy):
    """
    MarkovActuarial Strategy
    Leverages Hidden Markov Models (HMM) to detect market regimes.
    Calibrated based on actuarial models/BMS-inspired logic.
    """
    INTERFACE_VERSION = 3

    # Strategy parameters
    timeframe = '5m'
    stoploss = -0.10
    trailing_stop = True
    process_only_new_candles = True
    use_exit_signal = True
    exit_profit_only = False
    ignore_roi_if_entry_signal = False

    # Minimal ROI designed for the strategy
    minimal_roi = {
        "60": 0.01,
        "30": 0.02,
        "0": 0.05
    }

    def populate_indicators(self, dataframe: pd.DataFrame, metadata: dict) -> pd.DataFrame:
        # TA: RSI, MACD, BB
        dataframe['rsi'] = ta.RSI(dataframe)
        
        # States: bin returns
        returns = dataframe['close'].pct_change().dropna()
        if len(returns) > 100:  # Ensure enough data for training
            # Calibrate regimes using HMM
            model = hmm.GaussianHMM(n_components=3, covariance_type="diag", n_iter=100)
            model.fit(returns.values.reshape(-1, 1))
            
            # Predict regimes for the whole series (for simplicity in populate_indicators)
            # In live trading, you'd ideally use a rolling window or cached model
            regimes = model.predict(returns.values.reshape(-1, 1))
            # Pad with NaN for the first element
            dataframe['regime'] = np.concatenate([[np.nan], regimes])
        else:
            dataframe['regime'] = 0

        return dataframe

    def populate_entry_trend(self, dataframe: pd.DataFrame, metadata: dict) -> pd.DataFrame:
        dataframe.loc[
            (
                (dataframe['regime'] == 1) &  # Bullish regime
                (dataframe['rsi'] < 30)       # Oversold
            ),
            'enter_long'] = 1

        return dataframe

    def populate_exit_trend(self, dataframe: pd.DataFrame, metadata: dict) -> pd.DataFrame:
        dataframe.loc[
            (
                (dataframe['regime'] == 0) |  # Bearish/Neutral regime
                (dataframe['rsi'] > 70)       # Overbought
            ),
            'exit_long'] = 1
        
        return dataframe
