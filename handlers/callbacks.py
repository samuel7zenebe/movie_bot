from telegram import Update
from telegram.ext import ContextTypes
from moviebot.handlers.genres import genre_browse_callback
from moviebot.handlers.movie_detail import show_movie_detail


async def handle_callback(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    data = query.data

    if data.startswith("movie:"):
        movie_id = int(data.split(":")[1])
        await show_movie_detail(update, ctx, movie_id)
    elif data.startswith("genre:") or data == "genres_menu":
        await genre_browse_callback(update, ctx)