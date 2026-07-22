from telegram import Update
from telegram.ext import ContextTypes
from moviebot.tmdb.client import get_movie_details
from moviebot.utils.formatters import build_movie_card
from moviebot.config import TMDB_IMG, log


async def show_movie_detail(update: Update, ctx: ContextTypes.DEFAULT_TYPE, movie_id: int):
    query = update.callback_query
    await query.answer()

    await query.edit_message_text("⏳ Fetching movie details…")
    try:
        movie = get_movie_details(movie_id)
        card = build_movie_card(movie)
        tmdb_url = f"https://www.themoviedb.org/movie/{movie_id}"

        similar = movie.get("similar", {}).get("results", [])[:3]
        buttons = []
        if similar:
            from telegram import InlineKeyboardButton, InlineKeyboardMarkup
            buttons.append([
                InlineKeyboardButton(s["title"][:22], callback_data=f"movie:{s['id']}")
                for s in similar
            ])
        buttons.append([InlineKeyboardButton("🌐 TMDB Page", url=tmdb_url)])
        keyboard = InlineKeyboardMarkup(buttons)

        poster = movie.get("poster_path")
        if poster:
            await query.message.reply_photo(
                photo=f"{TMDB_IMG}{poster}",
                caption=card,
                parse_mode="Markdown",
                reply_markup=keyboard,
            )
            await query.delete_message()
        else:
            await query.edit_message_text(
                card,
                parse_mode="Markdown",
                reply_markup=keyboard,
                disable_web_page_preview=False,
            )
    except Exception as e:
        log.error("Detail error: %s", e)
        await query.edit_message_text(f"❌ Could not fetch details: {e}")