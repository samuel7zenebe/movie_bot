from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    CallbackQueryHandler,
    filters,
)
from moviebot.config import TELEGRAM_TOKEN, TMDB_API_KEY, log
from moviebot.handlers.core import (
    cmd_start,
    cmd_help,
    cmd_genres,
    handle_text,
)
from moviebot.handlers.discovery import (
    cmd_search,
    cmd_trending,
    cmd_popular,
    cmd_top,
    cmd_upcoming,
)
from moviebot.handlers.callbacks import handle_callback


def create_app():
    if TELEGRAM_TOKEN == "YOUR_TELEGRAM_BOT_TOKEN":
        print("❌  Set TELEGRAM_TOKEN environment variable first!")
        print("   set TELEGRAM_TOKEN=your-token-here   (Windows)")
        print("   export TELEGRAM_TOKEN='your-token-here'  (Linux/Mac)")
        return None
    if TMDB_API_KEY == "YOUR_TMDB_API_KEY":
        print("❌  Set TMDB_API_KEY environment variable first!")
        print("   Get a free key at: https://www.themoviedb.org/settings/api")
        return None

    app = Application.builder().token(TELEGRAM_TOKEN).build()

    app.add_handler(CommandHandler("start", cmd_start))
    app.add_handler(CommandHandler("help", cmd_help))
    app.add_handler(CommandHandler("search", cmd_search))
    app.add_handler(CommandHandler("trending", cmd_trending))
    app.add_handler(CommandHandler("popular", cmd_popular))
    app.add_handler(CommandHandler("top", cmd_top))
    app.add_handler(CommandHandler("upcoming", cmd_upcoming))
    app.add_handler(CommandHandler("genres", cmd_genres))
    app.add_handler(CallbackQueryHandler(handle_callback))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))

    return app


def main():
    app = create_app()
    if app is None:
        return

    print("🎬 MovieBot is running! Press Ctrl+C to stop.")
    app.run_polling(drop_pending_updates=True)