from telegram import Update
from telegram.ext import ContextTypes
from moviebot.tmdb.client import search_movies
from moviebot.utils.formatters import build_search_results
from moviebot.config import log


async def cmd_start(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    name = update.effective_user.first_name or "there"
    await update.message.reply_text(
        f"🎬 *Hey {name}, welcome to MovieBot!*\n\n"
        "I can search for any movie and give you full details:\n"
        "• Cast & Director\n"
        "• Rating & Runtime\n"
        "• Budget & Revenue\n"
        "• Trailer links\n\n"
        "Just *type a movie name* to search, or use:\n"
        "`/search <title>` — Search movies\n"
        "`/trending` — Today's trending movies\n"
        "`/popular` — Most popular movies\n"
        "`/top` — Top rated movies\n"
        "`/upcoming` — 🆕 Coming soon to cinemas\n"
        "`/genres` — 🆕 Browse movies by genre\n"
        "`/help` — Show this help",
        parse_mode="Markdown",
    )


async def cmd_help(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📖 *MovieBot Commands:*\n\n"
        "`/search <title>` — Search for a movie\n"
        "`/trending` — Trending movies today\n"
        "`/popular` — Most popular movies\n"
        "`/top` — Top rated movies\n"
        "`/upcoming` — Movies coming soon to cinemas\n"
        "`/genres` — Browse movies by genre\n\n"
        "Or just *type any movie name* directly!",
        parse_mode="Markdown",
    )


async def cmd_genres(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    from moviebot.utils.formatters import build_genre_menu
    keyboard = build_genre_menu()
    await update.message.reply_text(
        "🎭 *Browse by Genre*\n\nPick a genre to explore movies:",
        parse_mode="Markdown",
        reply_markup=keyboard,
    )


async def handle_text(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    query = update.message.text.strip()
    if query.startswith("/"):
        return
    await do_movie_search(update, ctx, query)


async def do_movie_search(update: Update, ctx: ContextTypes.DEFAULT_TYPE, query: str):
    msg = await update.message.reply_text(f"🔍 Searching for *{query}*…", parse_mode="Markdown")
    try:
        data    = search_movies(query)
        results = data.get("results", [])
        if not results:
            await msg.edit_text(f"😔 No movies found for *{query}*.", parse_mode="Markdown")
            return
        text, keyboard = build_search_results(results)
        await msg.edit_text(text, parse_mode="Markdown", reply_markup=keyboard)
    except Exception as e:
        log.error("Search error: %s", e)
        await msg.edit_text(f"❌ Something went wrong: {e}")