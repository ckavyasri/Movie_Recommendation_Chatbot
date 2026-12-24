
import pandas as pd
from pathlib import Path


# Get the location of movies.csv
DATA_PATH = Path(__file__).parent / "movies.csv"


def load_movies():

    # Read the CSV file
    movies = pd.read_csv(DATA_PATH)

    # Display confirmation
    print("Movie dataset loaded successfully!")

    return movies


# Test this file independently
if __name__ == "__main__":

    movies = load_movies()

    print("\nFirst five movies:")
    print(movies.head())

    print("\nTotal movies:", len(movies))

    print("\nAvailable languages:")
    print(movies["language"].unique())
