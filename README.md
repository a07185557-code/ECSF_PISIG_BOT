# EMON Security Bot

A Telegram bot for basic URL warning-sign checks and suspicious-link reporting.
It does not create phishing pages, collect credentials, or request OTPs.

## Requirements
- Python 3.10+
- A Telegram bot token created through Telegram's official BotFather

## Setup
1. Extract the project ZIP.
2. Create a virtual environment:
   `python -m venv .venv`
3. Activate it:
   - Windows: `.venv\Scripts\activate`
   - macOS/Linux: `source .venv/bin/activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Copy `.env.example` to `.env`.
6. Add your bot token and your Telegram numeric user ID to `.env`.
7. Start: `python bot.py`

## Commands
- `/start`
- `/help`
- `/menu`
- `/scan https://example.com`
- `/report https://suspicious.example`
- `/stats` (admin only)

## Important
The URL checker uses local heuristics only. A green result does not prove a URL is safe.
Do not submit private URLs containing access tokens or personal information.
Never ask users for passwords, login codes, or OTPs.
