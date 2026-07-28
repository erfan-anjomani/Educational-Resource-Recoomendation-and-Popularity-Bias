import pandas as pd

def recommend_movies(user_id, user_movie_matrix, similarity_matrix, movies, n = 10):
    user_ratings = user_movie_matrix.loc[user_id].dropna()
    recommendation_scores = {}
    similarity_sums = {}

    for rated_movie, rating in user_ratings.items():
        similar_movies = similarity_matrix[rated_movie]

        for movie_id, similarity in similar_movies.items():
            if movie_id in user_ratings.index:
                continue
            recommendation_scores[movie_id] = (
                recommendation_scores.get(movie_id, 0) + similarity * rating)
            similarity_sums[movie_id] = ( similarity_sums.get(movie_id, 0) + abs(similarity))
    normalized_scores = {
        movie_id: 
        recommendation_scores[movie_id] / similarity_sums[movie_id] for movie_id in recommendation_scores if similarity_sums[movie_id] != 0}
    recommendations = (
        pd.DataFrame(
            normalized_scores.items(),
            columns=["movie_id", "score"]).sort_values("score", ascending=False).head(n)
    )

    recommendations = recommendations.merge(
        movies[["movie_id", "title"]], on="movie_id")

    return recommendations[["movie_id", "title", "score"]]
            