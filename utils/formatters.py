from telegram import InlineKeyboardButton, InlineKeyboardMarkup
from moviebot.config import GENRES, TMDB_IMG


def format_runtime(minutes: int) -> str:
    if not minutes:
        return "N/A"
    h, m = divmod(minutes, 60)
    return f"{h}h {m}m" if h else f"{m}m"


def star_rating(vote: float) -> str:
    stars = round(vote / 2)
    return "⭐" * stars + "☆" * (5 - stars)


def build_movie_card(movie: dict) -> str:
    title    = movie.get("title", "Unknown")
    original = movie.get("original_title", "")
    tagline  = movie.get("tagline", "")
    overview = movie.get("overview", "No description available.")
    release  = movie.get("release_date", "")[:4] or "N/A"
    rating   = movie.get("vote_average", 0)
    votes    = movie.get("vote_count", 0)
    runtime  = format_runtime(movie.get("runtime", 0))
    status   = movie.get("status", "N/A")
    lang     = (movie.get("original_language") or "").upper()
    budget   = movie.get("budget", 0)
    revenue  = movie.get("revenue", 0)
    genres   = ", ".join(g["name"] for g in movie.get("genres", [])) or "N/A"

    cast      = movie.get("credits", {}).get("cast", [])[:5]
    cast_str  = ", ".join(c["name"] for c in cast) or "N/A"
    crew      = movie.get("credits", {}).get("crew", [])
    directors = [c["name"] for c in crew if c.get("job") == "Director"]
    dir_str   = ", ".join(directors) or "N/A"

    videos  = movie.get("videos", {}).get("results", [])
    trailer = next(
        (v for v in videos if v.get("type") == "Trailer" and v.get("site") == "YouTube"),
        None,
    )
    trailer_line = f"🎬 [Watch Trailer](https://youtu.be/{trailer['key']})" if trailer else ""

    money = ""
    if budget:  money += f"\n💰 *Budget:* ${budget:,}"
    if revenue: money += f"\n📈 *Revenue:* ${revenue:,}"

    lines = [f"🎞 *{title}*" + (f" _{original}_" if original != title else "")]
    if tagline:
        lines.append(f"_{tagline}_\n")
    lines += [
        f"📅 *Year:* {release}  |  🕐 *Runtime:* {runtime}",
        f"🌐 *Language:* {lang}  |  📌 *Status:* {status}",
        f"🎭 *Genres:* {genres}",
        f"⭐ *Rating:* {star_rating(rating)} {rating:.1f}/10  ({votes:,} votes)",
        "",
        f"🎬 *Director:* {dir_str}",
        f"👥 *Cast:* {cast_str}",
        money,
        "",
        f"📖 *Overview:*\n{overview[:600]}{'…' if len(overview) > 600 else ''}",
    ]
    if trailer_line:
        lines += ["", trailer_line]
    return "\n".join(l for l in lines if l is not None)


def build_search_results(results: list, header: str = "🔍 *Search Results:*") -> tuple:
    text    = header + "\n\n"
    buttons = []
    for i, m in enumerate(results[:8], 1):
        title    = m.get("title", "?")
        year     = (m.get("release_date") or "")[:4]
        rating   = m.get("vote_average", 0)
        year_str = f" ({year})" if year else ""
        text += f"{i}. *{title}*{year_str} — ⭐ {rating:.1f}\n"
        buttons.append([
            InlineKeyboardButton(
                f"{i}. {title}{year_str}",
                callback_data=f"movie:{m['id']}",
            )
        ])
    return text, InlineKeyboardMarkup(buttons)


def build_upcoming_list(results: list) -> tuple:
    from datetime import datetime
    
    text    = "🎟 *Upcoming Movies:*\n\n"
    buttons = []
    for i, m in enumerate(results[:8], 1):
        title   = m.get("title", "?")
        date    = m.get("release_date", "TBA")
        rating  = m.get("vote_average", 0)
        try:
            d = datetime.strptime(date, "%Y-%m-%d")
            date_str = d.strftime("%b %d, %Y")
        except Exception:
            date_str = date
        text += f"{i}. *{title}*\n    📅 {date_str}  ⭐ {rating:.1f}\n\n"
        buttons.append([
            InlineKeyboardButton(
                f"{i}. {title} ({date_str})",
                callback_data=f"movie:{m['id']}",
            )
        ])
    return text, InlineKeyboardMarkup(buttons)


def build_genre_menu() -> InlineKeyboardMarkup:
    items   = list(GENRES.items())
    buttons = []
    for i in range(0, len(items), 2):
        row = []
        for gid, gname in items[i:i+2]:
            row.append(InlineKeyboardButton(gname, callback_data=f"genre:{gid}:1"))
        buttons.append(row)
    return InlineKeyboardMarkup(buttons)