
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def create_vectors(movies):

    # Create TF-IDF object
    vectorizer = TfidfVectorizer()

    # Convert movie descriptions into numerical vectors
    movie_vectors = vectorizer.fit_transform(
        movies["combined_features"]
    )

    return movie_vectors, vectorizer


def calculate_similarity(movie_vectors):

    # Compare all movie vectors
    similarity_matrix = cosine_similarity(movie_vectors)

    return similarity_matrix


def recommend_movies(
    movie_title,
    movies,
    similarity_matrix,
    top_n=5
):

    # Find the selected movie
    matching_movies = movies[
        movies["title"].str.casefold()
        == movie_title.casefold()
    ]

    # Check whether the movie exists
    if matching_movies.empty:
        return None

    # Get the movie's position in the dataset
    movie_index = matching_movies.index[0]

    # Get similarity scores
    scores = list(
        enumerate(similarity_matrix[movie_index])
    )

    # Sort by highest similarity
    scores = sorted(
        scores,
        key=lambda x: x[1],
        reverse=True
    )

    # Remove the selected movie itself
    scores = [
        score for score in scores
        if score[0] != movie_index
    ]

    # Select top recommendations
    top_movies = scores[:top_n]

    # Get movie details
    recommendations = movies.iloc[
        [score[0] for score in top_movies]
    ][["title", "language", "genre", "year"]].copy()

    # Add similarity scores
    recommendations["similarity_score"] = [
        round(score[1], 3)
        for score in top_movies
    ]

    return recommendations
