#!/bin/zsh
# Verification script for Trading Bot System

CWD="/Users/alexandriajohn/.gemini/antigravity/scratch/trading-bots"
cd $CWD

source .venv/bin/activate

echo "--- 1. Checking Dependencies ---"
python -c "import talib; print('TA-Lib version:', talib.__version__)"
$CWD/.venv/bin/freqtrade --version

echo "\n--- 2. Downloading Historical Data (BTC/USDT) ---"
$CWD/.venv/bin/freqtrade download-data --exchange binanceus --pairs BTC/USDT --timeframes 5m --timerange 20250101-20250105

echo "\n--- 3. Running Backtest ---"
$CWD/.venv/bin/freqtrade backtesting --strategy MarkovActuarial --config config_bitunix.json --timerange 20250101-20250105

echo "\n--- 4. Checking Strategy Stats ---"
# This is a placeholder for custom validation logic
