import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

def compute_item_similarity(user_movie_matrix: pd.DataFrame) -> pd.DataFrame:

    similarity = cosine_similarity(
        user_movie_matrix.fillna(0).T
    )

    similarity_df = pd.DataFrame(
        similarity,
        index=user_movie_matrix.columns,
        columns=user_movie_matrix.columns
    )

    return similarity_df