FiscoPro – Multilingual Telegram Bot

FiscoPro is a multilingual Telegram bot project focused on providing general, introductory information about tax and administrative topics in Italy.

Project overview

• Languages: Italian, Persian, and English
• Platform: Telegram Bot API
• Language: Python
• Bot framework: aiogram 3
• Configuration: environment variables via python-dotenv
• Data storage: SQLite for user language preferences

Main features

• Interactive Telegram menu
• Language selection and saved language preference
• Topic-based informational sections
• Contact and project information sections
• Configuration through environment variables

Technology

The project uses Python, aiogram, SQLite, and python-dotenv. The bot is designed to run as a continuously running polling process on a VPS or compatible cloud host.

Setup

1. Install Python 3.10 or newer.
2. Create a virtual environment:
  python -m venv .venv
3. Activate the virtual environment.
4. Install dependencies:
  pip install -r requirements.txt
5. Copy .env.example to .env and add your own Telegram bot token and contact username.
6. Run the application entry point:
  python main.py

Configuration

• BOT_TOKEN: Telegram bot token obtained from BotFather.
• CONTACT_USERNAME: Telegram username used for the contact link, without the @ symbol.

Never commit .env, bot tokens, database files, or personal user data.

Scope and disclaimer

FiscoPro is an independent informational software project. Its content is for general information and does not replace individualized professional advice. Tax rules change and must be checked against current official sources. The bot does not claim government affiliation or professional authorization, and it should not be used to perform regulated activities outside the operator’s legal scope.

Portfolio note

This public repository is a portfolio overview. The production source code and operational data are maintained separately and are not included in this public showcase.
