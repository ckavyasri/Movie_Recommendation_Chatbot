
import pandas as pd


def clean_movie_data(movies):

    # Create a copy to avoid changing the original data
    movies = movies.copy()

    # Remove duplicate movies
    movies = movies.drop_duplicates(
        subset=["title", "language"]
    )

    # Handle missing values
    movies["overview"] = movies["overview"].fillna(
        "No description available"
    )

    movies["genre"] = movies["genre"].fillna("unknown")
    movies["mood"] = movies["mood"].fillna("unknown")

    # Remove unnecessary spaces
    movies["title"] = movies["title"].str.strip()

    movies["language"] = (
        movies["language"].str.strip().str.title()
    )

    # Convert year into numeric values
    movies["year"] = pd.to_numeric(
        movies["year"], errors="coerce"
    )

    # Reset row numbers
    movies = movies.reset_index(drop=True)

    return movies


def create_combined_features(movies):

    # Combine important movie information
    movies["combined_features"] = (
        movies["language"] + " " +
        movies["genre"].str.replace(
            "|", " ", regex=False
        ) + " " +
        movies["mood"] + " " +
        movies["overview"]
    )

    return movies
