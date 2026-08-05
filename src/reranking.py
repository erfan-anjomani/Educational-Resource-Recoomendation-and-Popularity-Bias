import numpy as np


def apply_popularity_penalty(
    recommendations,
    movie_popularity,
    alpha=1.0
):
    recommendations = recommendations.merge(
        movie_popularity,
        on="movie_id"
    )

    recommendations["adjusted_score"] = (
        recommendations["score"] /
        np.log1p(recommendations["rating_count"]) ** alpha
    )

    return recommendations.sort_values(
        by="adjusted_score",
        ascending=False
    )