from pathlib import Path
import pandas as pd

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "ml-100K"

def load_ratings():
    cols = ["user_id", "movie_id", "rating", "timestamp"]
    df = pd.read_csv(DATA_DIR / "u.data", sep="\t", names=cols,)

    return df

def load_movies():
    genre_cols = [
        "Unknown", "Action", "Adventure", "Animation", "Children",
        "Comedy", "Crime", "Documentary", "Drama", "Fantasy", "FilmNoir",
        "Horror", "Musical", "Mystery", "Romance", "Sci-Fi", "Thriller", "War", "Western"
    ]

    movies = pd.read_csv(DATA_DIR / "u.item", sep="|", encoding="latin-1", header=None)

    movies.columns = [
        "movie_id",
        "title",
        "release_date",
        "video_release_date",
        "IMSB_URL",
        *genre_cols,
    ]

    return movies
