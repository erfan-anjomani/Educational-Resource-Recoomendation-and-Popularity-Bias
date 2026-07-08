import pandas as pd

def create_user_movie_matrix(ratings: pd.DataFrame) -> pd.DataFrame:
    # Creates the user-movie interaction matrix.
    # Rows represent users, and columns represent movies.
    #Values are movie ratings.

    return ratings.pivot_table(
        index="user_id",
        columns="movie_id",
        values="rating"
    )