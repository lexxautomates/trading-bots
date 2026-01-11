from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
import requests
import json
import logging

# Enable logging
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)

# Configuration for Freqtrade API
FREQTRADE_API_URL = "http://127.0.0.1:8080/api/v1"
FREQTRADE_USER = "freqtrade"
FREQTRADE_PASS = "password"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send a message when the command /start is issued."""
    await update.message.reply_text("Trading Bot Interface Active. Use /status to check P&L.")

async def status(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Query Freqtrade API for status."""
    try:
        # Example call to Freqtrade API
        # response = requests.get(f"{FREQTRADE_API_URL}/status", auth=(FREQTRADE_USER, FREQTRADE_PASS))
        # stats = response.json()
        # For now, sending a mock response as requested
        await update.message.reply_text("Crypto P&L: +2.3% | Regime: Bull")
    except Exception as e:
        await update.message.reply_text(f"Error querying Freqtrade: {str(e)}")

def main() -> None:
    """Start the bot."""
    # Replace 'TOKEN' with your actual bot token from @BotFather
    TOKEN = "REPLACE_WITH_YOUR_BOT_TOKEN"
    
    application = Application.builder().token(TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("status", status))

    print("Telegram bot is running...")
    application.run_polling()

if __name__ == "__main__":
    main()
