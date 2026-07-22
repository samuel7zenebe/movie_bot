import requests
from moviebot.config import TMDB_BASE, TMDB_API_KEY


def tmdb_get(endpoint: str, **params) -> dict:
    resp = requests.get(
        f"{TMDB_BASE}{endpoint}",
        params={"api_key": TMDB_API_KEY, **params},
        timeout=10,
    )
    resp.raise_for_status()
    return resp.json()


def search_movies(query: str, page: int = 1) -> dict:
    return tmdb_get("/search/movie", query=query, page=page, include_adult=False)


def get_movie_details(movie_id: int) -> dict:
    return tmdb_get(f"/movie/{movie_id}", append_to_response="credits,videos,similar")


def get_movies_by_genre(genre_id: int, page: int = 1) -> dict:
    return tmdb_get(
        "/discover/movie",
        with_genres=genre_id,
        sort_by="popularity.desc",
        page=page,
        include_adult=False,
    )


def get_upcoming() -> dict:
    return tmdb_get("/movie/upcoming", region="US")


def get_trending() -> dict:
    return tmdb_get("/trending/movie/day")


def get_popular() -> dict:
    return tmdb_get("/movie/popular")


def get_top_rated() -> dict:
    return tmdb_get("/movie/top_rated")