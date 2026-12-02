"""
FiscoPro - public portfolio demonstration
A multilingual Telegram bot demo built with Python, aiogram 3 and SQLite.

This is a portfolio-safe demonstration, not the private production source.
It intentionally excludes the production bot token, private database,
proprietary long-form content and business-specific workflows.
"""

import asyncio
import os
import sqlite3
from pathlib import Path

from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import (
    Message,
    CallbackQuery,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
)

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

BOT_TOKEN = os.getenv("BOT_TOKEN", "").strip()
CONTACT_USERNAME = os.getenv("CONTACT_USERNAME", "").strip().lstrip("@")
DATABASE_PATH = BASE_DIR / "fiscopro_demo.db"

LANGUAGES = {
    "it": "🇮🇹 Italiano",
    "fa": "🇮🇷 فارسی",
    "en": "🇬🇧 English",
}

# Short sample texts for demonstration. The production content is not included.
TEXT = {
    "it": {
        "welcome": "Benvenuto in FiscoPro!\nScegli una sezione informativa:",
        "vat": "Partita IVA\n\nInformazioni introduttive sugli aspetti da valutare prima di avviare un'attività in Italia.",
        "flat": "Regime Forfettario\n\nPanoramica generale dei requisiti e degli aspetti da verificare caso per caso.",
        "invoice": "Fatturazione\n\nInformazioni introduttive sulla fatturazione elettronica e sull'organizzazione dei documenti.",
        "inps": "INPS e contributi\n\nPanoramica degli aspetti previdenziali che possono dipendere dal tipo di attività.",
        "deadlines": "Scadenze fiscali\n\nPromemoria generale sull'importanza di verificare le scadenze ufficiali aggiornate.",
        "about": "FiscoPro è una dimostrazione di progetto: bot Telegram multilingue realizzato con Python, aiogram e SQLite.",
        "contact": "Per informazioni sul progetto, usa il contatto Telegram configurato.",
        "language": "Seleziona la lingua:",
        "menu": "Menu principale",
        "disclaimer": "Informazioni generali a scopo informativo. Non sostituiscono una valutazione professionale del caso concreto.",
        "services": "Servizi\n\nQuesta demo mostra una sezione informativa. Le attività effettivamente offerte devono essere definite nel rispetto delle competenze e dei limiti previsti dalla legge.",
    },
    "fa": {
        "welcome": "به FiscoPro خوش آمدید!\nیک بخش را انتخاب کنید:",
        "vat": "Partita IVA\n\nاطلاعات مقدماتی درباره مواردی که پیش از شروع فعالیت در ایتالیا باید بررسی شوند.",
        "flat": "Regime Forfettario\n\nمروری عمومی بر شرایط و مواردی که باید برای هر شخص جداگانه بررسی شوند.",
        "invoice": "صدور فاکتور\n\nاطلاعات مقدماتی درباره فاکتور الکترونیکی و سازمان‌دهی اسناد.",
        "inps": "INPS و حق بیمه\n\nمروری بر تعهدات بیمه‌ای که ممکن است به نوع فعالیت بستگی داشته باشند.",
        "deadlines": "مهلت‌های مالیاتی\n\nیادآوری عمومی درباره اهمیت بررسی مهلت‌های رسمی و به‌روز.",
        "about": "FiscoPro نمونه‌ای از یک پروژه ربات تلگرام چندزبانه است که با Python، aiogram و SQLite ساخته شده است.",
        "contact": "برای اطلاعات درباره پروژه، از راه ارتباطی تلگرام تنظیم‌شده استفاده کنید.",
        "language": "زبان را انتخاب کنید:",
        "menu": "منوی اصلی",
        "disclaimer": "اطلاعات عمومی و صرفاً اطلاع‌رسانی است و جایگزین بررسی تخصصی شرایط هر پرونده نیست.",
        "services": "خدمات\n\nاین نسخه نمایشی یک بخش اطلاع‌رسانی را نشان می‌دهد. خدمات واقعی باید در چارچوب صلاحیت‌ها و محدودیت‌های قانونی تعریف شوند.",
    },
    "en": {
        "welcome": "Welcome to FiscoPro!\nChoose an information section:",
        "vat": "Partita IVA\n\nIntroductory information about points to consider before starting an activity in Italy.",
        "flat": "Flat-Rate Tax Regime\n\nA general overview of eligibility and matters that must be checked individually.",
        "invoice": "Invoicing\n\nIntroductory information about electronic invoicing and document organization.",
        "inps": "INPS and contributions\n\nAn overview of social security matters that may depend on the type of activity.",
        "deadlines": "Tax deadlines\n\nA general reminder to check current official deadlines.",
        "about": "FiscoPro is a project demonstration: a multilingual Telegram bot built with Python, aiogram and SQLite.",
        "contact": "For project information, use the configured Telegram contact.",
        "language": "Choose a language:",
        "menu": "Main menu",
        "disclaimer": "General information only. It does not replace a professional assessment of an individual case.",
        "services": "Services\n\nThis demo shows an information section. Any actual services must be defined within applicable professional competencies and legal limits.",
    },
}

BUTTONS = {
    "it": {
        "vat": "Partita IVA", "flat": "Regime Forfettario",
        "invoice": "Fatturazione", "inps": "INPS e contributi",
        "deadlines": "Scadenze fiscali", "services": "Servizi",
        "contact": "Contatti", "about": "Informazioni",
        "language": "Lingua", "menu": "Menu principale",
    },
    "fa": {
        "vat": "Partita IVA", "flat": "Regime Forfettario",
        "invoice": "صدور فاکتور", "inps": "INPS و حق بیمه",
        "deadlines": "مهلت‌های مالیاتی", "services": "خدمات",
        "contact": "ارتباط با ما", "about": "درباره پروژه",
        "language": "زبان", "menu": "منوی اصلی",
    },
    "en": {
        "vat": "Partita IVA", "flat": "Flat-Rate Regime",
        "invoice": "Invoicing", "inps": "INPS and contributions",
        "deadlines": "Tax deadlines", "services": "Services",
        "contact": "Contact", "about": "About",
        "language": "Language", "menu": "Main menu",
    },
}

SECTION_KEYS = ("vat", "flat", "invoice", "inps", "deadlines", "services", "contact", "about")


def initialize_database() -> None:
    """Create the language-preference table if it does not exist."""
    with sqlite3.connect(DATABASE_PATH) as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS user_preferences (
                telegram_user_id INTEGER PRIMARY KEY,
                language TEXT NOT NULL
            )
            """
        )


def get_language(user_id: int) -> str:
    """Return a saved language, defaulting to Persian for new users."""
    with sqlite3.connect(DATABASE_PATH) as connection:
        row = connection.execute(
            "SELECT language FROM user_preferences WHERE telegram_user_id = ?",
            (user_id,),
        ).fetchone()
    return row[0] if row and row[0] in LANGUAGES else "fa"


def save_language(user_id: int, language: str) -> None:
    if language not in LANGUAGES:
        return
    with sqlite3.connect(DATABASE_PATH) as connection:
        connection.execute(
            """
            INSERT INTO user_preferences (telegram_user_id, language)
            VALUES (?, ?)
            ON CONFLICT(telegram_user_id)
            DO UPDATE SET language = excluded.language
            """,
            (user_id, language),
        )


def main_menu(language: str) -> InlineKeyboardMarkup:
    labels = BUTTONS[language]
    rows = [
        [InlineKeyboardButton(text=labels["vat"], callback_data="section:vat")],
        [InlineKeyboardButton(text=labels["flat"], callback_data="section:flat")],
        [InlineKeyboardButton(text=labels["invoice"], callback_data="section:invoice")],
        [InlineKeyboardButton(text=labels["inps"], callback_data="section:inps")],
        [InlineKeyboardButton(text=labels["deadlines"], callback_data="section:deadlines")],
        [InlineKeyboardButton(text=labels["services"], callback_data="section:services")],
        [
            InlineKeyboardButton(text=labels["contact"], callback_data="section:contact"),
            InlineKeyboardButton(text=labels["about"], callback_data="section:about"),
        ],
        [InlineKeyboardButton(text=labels["language"], callback_data="choose_language")],
    ]
    return InlineKeyboardMarkup(inline_keyboard=rows)


def language_menu() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text=label, callback_data=f"language:{code}")]
            for code, label in LANGUAGES.items()
        ]
    )


async def main() -> None:
    if not BOT_TOKEN:
        raise RuntimeError(
            "BOT_TOKEN is missing. Create a local .env file using .env.example."
        )

    initialize_database()
    bot = Bot(token=BOT_TOKEN)
    dispatcher = Dispatcher()

    @dispatcher.message(CommandStart())
    async def start_handler(message: Message) -> None:
        language = get_language(message.from_user.id)
        await message.answer(
            f"{TEXT[language]['welcome']}\n\n{TEXT[language]['disclaimer']}",
            reply_markup=main_menu(language),
        )

    @dispatcher.callback_query(F.data == "choose_language")
    async def choose_language_handler(query: CallbackQuery) -> None:
        language = get_language(query.from_user.id)
        await query.message.edit_text(
            TEXT[language]["language"],
            reply_markup=language_menu(),
        )
        await query.answer()

    @dispatcher.callback_query(F.data.startswith("language:"))
    async def language_handler(query: CallbackQuery) -> None:
        language = query.data.split(":", 1)[1]
        save_language(query.from_user.id, language)
        await query.message.edit_text(
            f"{TEXT[language]['welcome']}\n\n{TEXT[language]['disclaimer']}",
            reply_markup=main_menu(language),
        )
        await query.answer()

    @dispatcher.callback_query(F.data.startswith("section:"))
    async def section_handler(query: CallbackQuery) -> None:
        section = query.data.split(":", 1)[1]
        if section not in SECTION_KEYS:
            await query.answer("Unknown section", show_alert=True)
            return

        language = get_language(query.from_user.id)
        text = TEXT[language][section]
        buttons = [
            [InlineKeyboardButton(
                text=BUTTONS[language]["menu"],
                callback_data="main_menu",
            )]
        ]

        if section == "contact" and CONTACT_USERNAME:
            buttons.insert(
                0,
                [InlineKeyboardButton(
                    text="Telegram",
                    url=f"https://t.me/{CONTACT_USERNAME}",
                )],
            )

        await query.message.edit_text(
            f"{text}\n\n{TEXT[language]['disclaimer']}",
            reply_markup=InlineKeyboardMarkup(inline_keyboard=buttons),
        )
        await query.answer()

    @dispatcher.callback_query(F.data == "main_menu")
    async def main_menu_handler(query: CallbackQuery) -> None:
        language = get_language(query.from_user.id)
        await query.message.edit_text(
            TEXT[language]["welcome"],
            reply_markup=main_menu(language),
        )
        await query.answer()

    await dispatcher.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
