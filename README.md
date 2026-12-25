# Telegram Gemini Assistant

A Telegram bot that answers its owner's messages with Google Gemini and keeps the conversation
context while it is running. Messages from anyone else are refused.

## Run it

1. `pip install -r requirements.txt`
2. Set `TELEGRAM_TOKEN`, `TELEGRAM_OWNER_ID` and `GEMINI_API_KEY` as environment variables.
   `GEMINI_MODEL` and `ASSISTANT_PROMPT` are optional.
3. `python bot.py`
