import os
from dotenv import load_dotenv
import logging

load_dotenv()

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN", "YOUR_TELEGRAM_BOT_TOKEN")
TMDB_API_KEY   = os.getenv("TMDB_API_KEY",   "YOUR_TMDB_API_KEY")

TMDB_BASE = "https://api.themoviedb.org/3"
TMDB_IMG  = "https://image.tmdb.org/t/p/w500"

logging.basicConfig(
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    level=logging.INFO,
)

log = logging.getLogger(__name__)

GENRES = {
    28:    "🥊 Action",
    12:    "🌍 Adventure",
    16:    "🎨 Animation",
    35:    "😂 Comedy",
    80:    "🔫 Crime",
    99:    "🎥 Documentary",
    18:    "🎭 Drama",
    10751: "👨‍👩‍👧 Family",
    14:    "🧙 Fantasy",
    36:    "📜 History",
    27:    "👻 Horror",
    10402: "🎵 Music",
    9648:  "🔍 Mystery",
    10749: "💕 Romance",
    878:   "🚀 Sci-Fi",
    53:    "😱 Thriller",
    10752: "⚔️ War",
    37:    "🤠 Western",
}