from telegram import Update
from telegram.ext import ContextTypes
from moviebot.tmdb.client import get_trending, get_popular, get_top_rated, get_upcoming
from moviebot.utils.formatters import build_search_results, build_upcoming_list
from moviebot.config import log


async def cmd_search(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    query = " ".join(ctx.args).strip() if ctx.args else ""
    if not query:
        await update.message.reply_text(
            "❓ Please provide a movie name.\nExample: `/search Inception`",
            parse_mode="Markdown",
        )
        return
    from moviebot.handlers.core import do_movie_search
    await do_movie_search(update, ctx, query)


async def cmd_trending(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    msg = await update.message.reply_text("🔥 Fetching trending movies…")
    try:
        data    = get_trending()
        results = data.get("results", [])[:8]
        text, keyboard = build_search_results(results, "🔥 *Trending Today:*")
        await msg.edit_text(text, parse_mode="Markdown", reply_markup=keyboard)
    except Exception as e:
        await msg.edit_text(f"❌ Error: {e}")


async def cmd_popular(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    msg = await update.message.reply_text("🌟 Fetching popular movies…")
    try:
        data    = get_popular()
        results = data.get("results", [])[:8]
        text, keyboard = build_search_results(results, "🌟 *Popular Movies:*")
        await msg.edit_text(text, parse_mode="Markdown", reply_markup=keyboard)
    except Exception as e:
        await msg.edit_text(f"❌ Error: {e}")


async def cmd_top(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    msg = await update.message.reply_text("🏆 Fetching top rated movies…")
    try:
        data    = get_top_rated()
        results = data.get("results", [])[:8]
        text, keyboard = build_search_results(results, "🏆 *Top Rated Movies:*")
        await msg.edit_text(text, parse_mode="Markdown", reply_markup=keyboard)
    except Exception as e:
        await msg.edit_text(f"❌ Error: {e}")


async def cmd_upcoming(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    msg = await update.message.reply_text("🎟 Fetching upcoming movies…")
    try:
        data    = get_upcoming()
        results = data.get("results", [])
        results = sorted(results, key=lambda m: m.get("release_date", ""))[:8]
        if not results:
            await msg.edit_text("😔 No upcoming movies found right now.")
            return
        text, keyboard = build_upcoming_list(results)
        await msg.edit_text(text, parse_mode="Markdown", reply_markup=keyboard)
    except Exception as e:
        log.error("Upcoming error: %s", e)
        await msg.edit_text(f"❌ Error: {e}")