from pathlib import Path
import pandas as pd

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "ml-100K"

def load_ratings():
    cols = ["user_id", "movie_id", "rating", "timestamp"]
    df = pd.read_csv(DATA_DIR / "u.data", sep="\t", names=cols,)

    return df

def load_movies():
    cols = [
        "Unknown", "Action", "Adventure", "Animation", "Children",
        "Comedy", "Crime", "Documentary", "Drama", "Fantasy", "FilmNoir",
        "Horror", "Musical", "Mystery", "Romance", "Sci-Fi", "Thriller", "War", "Western"
    ]

    return pd.read_csv(DATA_DIR / "u.item", sep="|", names=cols, encoding="latin-1")
