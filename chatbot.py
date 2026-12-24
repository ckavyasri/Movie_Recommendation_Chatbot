
from recommendation import recommend_movies


def format_movie_list(movie_data):

    result = []

    for _, movie in movie_data.iterrows():

        result.append(
            f"- **{movie['title']}** "
            f"({movie['language']}, {movie['year']}) "
            f"— {movie['genre']}"
        )

    return "\n".join(result)


def get_chatbot_response(
    user_message,
    movies,
    similarity_matrix
):

    message = user_message.lower().strip()

    if not message:
        return "Please tell me what kind of movie you want to watch."

    # 1. Check whether the user mentioned a movie title
    movie_titles = sorted(
        movies["title"].tolist(),
        key=len,
        reverse=True
    )

    for movie_title in movie_titles:

        if movie_title.lower() in message:

            recommendations = recommend_movies(
                movie_title,
                movies,
                similarity_matrix,
                top_n=5
            )

            if recommendations is not None:

                if recommendations.empty:
                    return "I couldn't find similar movies."

                return (
                    f"If you liked **{movie_title}**, "
                    "you may also enjoy:\n\n"
                    + format_movie_list(recommendations)
                )

    # 2. Detect language
    languages = [
        "telugu",
        "tamil",
        "hindi",
        "malayalam",
        "kannada"
    ]

    selected_language = None

    for language in languages:

        if language in message:
            selected_language = language
            break

    # 3. Detect genre
    genres = [
        "action",
        "romance",
        "comedy",
        "thriller",
        "drama",
        "crime",
        "fantasy",
        "adventure",
        "sports",
        "historical"
    ]

    selected_genre = None

    for genre in genres:

        if genre in message:
            selected_genre = genre
            break

    # 4. Detect mood
    moods = [
        "adventurous",
        "exciting",
        "inspiring",
        "intense",
        "romantic",
        "suspenseful",
        "thrilling",
        "emotional",
        "mysterious"
    ]

    selected_mood = None

    for mood in moods:

        if mood in message:
            selected_mood = mood
            break

    # 5. Filter movies using detected preferences
    filtered_movies = movies.copy()

    if selected_language:

        filtered_movies = filtered_movies[
            filtered_movies["language"].str.lower()
            == selected_language
        ]

    if selected_genre:

        filtered_movies = filtered_movies[
            filtered_movies["genre"].apply(
                lambda value: selected_genre in
                str(value).lower().split("|")
            )
        ]

    if selected_mood:

        filtered_movies = filtered_movies[
            filtered_movies["mood"].str.lower()
            == selected_mood
        ]

    # 6. Return recommendations
    if not filtered_movies.empty:

        return (
            "Here are some movies you might enjoy:\n\n"
            + format_movie_list(filtered_movies.head(5))
        )

    if selected_language or selected_genre or selected_mood:

        return (
            "Sorry! I couldn't find movies matching "
            "those preferences in my current dataset. "
            "Try another language, genre or mood."
        )

    return (
        "I can help you discover Indian movies! 🎬\n\n"
        "Try asking me:\n"
        "- Suggest a Telugu action movie.\n"
        "- Recommend a Hindi comedy movie.\n"
        "- Show me a Malayalam thriller.\n"
        "- Suggest an inspiring movie.\n"
        "- Recommend movies like RRR."
    )
