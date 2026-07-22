from telegram import Update
from telegram.ext import ContextTypes
from moviebot.tmdb.client import get_movies_by_genre
from moviebot.utils.formatters import build_search_results, build_genre_menu
from moviebot.config import GENRES, log


async def genre_browse_callback(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data

    if data == "genres_menu":
        keyboard = build_genre_menu()
        await query.edit_message_text(
            "🎭 *Browse by Genre*\n\nPick a genre to explore movies:",
            parse_mode="Markdown",
            reply_markup=keyboard,
        )
        return

    if data.startswith("genre:"):
        _, gid_str, page_str = data.split(":")
        genre_id = int(gid_str)
        page = int(page_str)
        genre_name = GENRES.get(genre_id, "Unknown")

        await query.edit_message_text(f"⏳ Loading {genre_name} movies…")
        try:
            result = get_movies_by_genre(genre_id, page)
            movies = result.get("results", [])[:8]
            total_p = result.get("total_pages", 1)

            if not movies:
                await query.edit_message_text("😔 No movies found for this genre.")
                return

            text, movie_buttons = build_search_results(
                movies, f"{genre_name} *Movies — Page {page}:*"
            )

            from telegram import InlineKeyboardButton, InlineKeyboardMarkup
            nav = []
            if page > 1:
                nav.append(InlineKeyboardButton("◀️ Prev", callback_data=f"genre:{genre_id}:{page-1}"))
            if page < total_p:
                nav.append(InlineKeyboardButton("Next ▶️", callback_data=f"genre:{genre_id}:{page+1}"))

            back_row = [InlineKeyboardButton("🎭 Back to Genres", callback_data="genres_menu")]

            all_buttons = movie_buttons.inline_keyboard + ([nav] if nav else []) + [back_row]
            keyboard = InlineKeyboardMarkup(all_buttons)

            await query.edit_message_text(text, parse_mode="Markdown", reply_markup=keyboard)
        except Exception as e:
            log.error("Genre error: %s", e)
            await query.edit_message_text(f"❌ Error fetching genre movies: {e}")