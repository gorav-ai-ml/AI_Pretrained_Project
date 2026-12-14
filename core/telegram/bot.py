
import os
import asyncio
import logging

from dotenv import load_dotenv
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

from core.brain import AURABrain


load_dotenv()

TELEGRAM_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
ALLOWED_USER_ID = os.getenv("TELEGRAM_ALLOWED_USER_ID")

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)

logger = logging.getLogger(__name__)

# Separate Gemini conversation for each authorized Telegram user.
user_brains = {}
user_locks = {}


def get_brain(user_id):
    if user_id not in user_brains:
        user_brains[user_id] = AURABrain()
        user_locks[user_id] = asyncio.Lock()

    return user_brains[user_id]


def is_authorized(update):
    if not ALLOWED_USER_ID:
        return False

    user = update.effective_user

    return (
        user is not None
        and str(user.id) == ALLOWED_USER_ID
    )


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user

    if not ALLOWED_USER_ID:
        await update.message.reply_text(
            "AURA Telegram setup!\n\n"
            f"Your Telegram User ID: {user.id}\n\n"
            "Owner verification abhi pending hai. "
            "Is ID ko apni .env file mein save karo."
        )
        return

    if not is_authorized(update):
        await update.message.reply_text(
            "Sorry, this AURA bot is private."
        )
        return

    await update.message.reply_text(
        "Hello! Main AURA hoon. \n\n"
        "Ab tum mujhse Telegram par chat kar sakte ho.\n"
        "Conversation reset karne ke liye /reset use karo."
    )


async def reset(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not is_authorized(update):
        await update.message.reply_text("This bot is private.")
        return

    user_id = update.effective_user.id

    user_brains.pop(user_id, None)
    user_locks.pop(user_id, None)

    await update.message.reply_text(
        "AURA conversation reset ho gayi!"
    )


async def handle_message(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    if not is_authorized(update):
        await update.message.reply_text(
            "This AURA bot is private."
        )
        return

    user_id = update.effective_user.id
    message = update.message.text.strip()

    if not message:
        return

    await update.message.reply_text("AURA soch rahi hai...")

    try:
        brain = get_brain(user_id)
        lock = user_locks[user_id]

        async with lock:
            answer = await asyncio.to_thread(
                brain.ask,
                message
            )

        answer = answer or "Mujhe jawab nahi mila."

        # Telegram message length limit handling.
        for index in range(0, len(answer), 4000):
            await update.message.reply_text(
                answer[index:index + 4000]
            )

    except Exception:
        logger.exception("Telegram message error")

        await update.message.reply_text(
            "AURA ko abhi technical problem aa rahi hai. "
            "Thodi der baad try karo."
        )


async def help_command(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    if not is_authorized(update):
        await update.message.reply_text("This bot is private.")
        return

    await update.message.reply_text(
        "AURA Commands:\n\n"
        "/start - Start AURA\n"
        "/reset - Reset conversation\n"
        "/help - Show help"
    )


def main():
    if not TELEGRAM_TOKEN:
        raise ValueError(
            "TELEGRAM_BOT_TOKEN .env file mein nahi mila."
        )

    application = (
        Application.builder()
        .token(TELEGRAM_TOKEN)
        .build()
    )

    application.add_handler(
        CommandHandler("start", start)
    )

    application.add_handler(
        CommandHandler("reset", reset)
    )

    application.add_handler(
        CommandHandler("help", help_command)
    )

    application.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND,
            handle_message
        )
    )

    print("AURA Telegram Bot is starting...")

    application.run_polling()


if __name__ == "__main__":
    main()
