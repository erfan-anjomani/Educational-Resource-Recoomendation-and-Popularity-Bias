# Movie Recommendation System

An item-based collaborative filtering recommender system built using the
MovieLens 100K dataset.

## Project Overview

This project explores how collaborative filtering can be used to recommend
movies based on users' previous ratings.

The project follows a simple, interpretable approach:

1. Explore and understand the MovieLens dataset.
2. Build an item-based collaborative filtering baseline.
3. Evaluate the baseline using held-out user interactions.
4. Investigate popularity bias and recommendation concentration.
5. Discuss the strengths and limitations of the approach.

The goal is not to build a highly complex recommendation system, but to
understand the behavior of a classical collaborative filtering method and
evaluate its limitations.

---

## Dataset

The project uses the MovieLens 100K dataset.

The dataset contains:

- 943 users
- 1,682 movies
- 100,000 ratings
- Ratings from 1 to 5

The main data used in the recommender consists of user-movie ratings.
Movie metadata is used to make the recommendations interpretable.

---

## Method

### Item-Based Collaborative Filtering

The baseline recommender represents users through their movie-rating
history and computes similarities between movies.

The main steps are:

`text
User ratings
↓
User-Movie Matrix
↓
Item-Item Similarity
↓
Weighted recommendation scores
↓
Top-K movie recommendations
