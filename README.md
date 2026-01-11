# Quantitative Multi-Market Trading System

This project contains a quantitative trading foundation for Crypto, Stocks, and Forex.

## Structure
- `user_data/strategies/markov_actuarial.py`: Core strategy using HMM regime switching.
- `config_bitunix.json`: Configuration for Crypto (currently set to Kraken/BinanceUS for testing).
- `config_alpaca.json`: Configuration for Stocks (Alpaca).
- `config_oanda.json`: Configuration for Forex (OANDA).
- `telegram_bot.py`: Interface for bot control via Telegram.
- `docker-compose.yml`: Infrastructure for multi-bot deployment.

## How to use

### Local Running
1. Activate virtual environment: `source .venv/bin/activate`
2. Run Backtest: `./verify_strategy.sh`
3. Run Day-run trade: `freqtrade trade --strategy MarkovActuarial --config config_bitunix.json`

### Docker Deployment
1. Update API keys in `config_*.json` and `docker-compose.yml`.
2. Run `docker-compose up -d`.

### Telegram Control
1. Update `TOKEN` in `telegram_bot.py`.
2. Run `python telegram_bot.py`.

## Notes on Exchanges
- **Bitunix**: Not natively supported in Freqtrade stable. Use `binanceus` or `kraken` for testing.
- **Stocks/Forex**: Requires Alpaca/OANDA API keys respectively.
