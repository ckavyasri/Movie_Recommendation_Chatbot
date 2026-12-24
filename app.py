
import streamlit as st

from data_loader import load_movies
from preprocessing import (
    clean_movie_data,
    create_combined_features
)
from recommendation import (
    create_vectors,
    calculate_similarity
)
from chatbot import get_chatbot_response


# 1. Configure Streamlit page
st.set_page_config(
    page_title="MovieMate",
    page_icon="🎬",
    layout="centered"
)


# 2. Application heading
st.title("🎬 MovieMate")

st.subheader(
    "Your Indian Movie Recommendation Chatbot"
)

st.write(
    "Hello! I am MovieMate. Tell me what kind "
    "of Indian movie you want to watch."
)


# 3. Load the recommendation system
@st.cache_resource
def load_recommendation_system():

    movies = load_movies()

    movies = clean_movie_data(movies)

    movies = create_combined_features(movies)

    movie_vectors, _ = create_vectors(movies)

    similarity_matrix = calculate_similarity(
        movie_vectors
    )

    return movies, similarity_matrix


movies, similarity_matrix = load_recommendation_system()


# 4. Display example questions
with st.expander("💡 Try asking MovieMate"):

    st.write("Suggest a Telugu action movie.")
    st.write("Recommend a Hindi comedy movie.")
    st.write("Show me a Malayalam thriller.")
    st.write("Suggest an inspiring movie.")
    st.write("Recommend movies like RRR.")


st.divider()


# 5. Create conversation history
if "messages" not in st.session_state:

    st.session_state.messages = [
        {
            "role": "assistant",
            "content": (
                "Hi! 👋 Welcome to MovieMate. "
                "Which Indian movie would you like to watch?"
            )
        }
    ]


# 6. Display previous conversations
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


# 7. Get message from user
user_message = st.chat_input(
    "Ask me for movie recommendations..."
)


# 8. Process the user's message
if user_message:

    # Display user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_message
        }
    )

    with st.chat_message("user"):

        st.markdown(user_message)

    # Generate chatbot response
    response = get_chatbot_response(
        user_message,
        movies,
        similarity_matrix
    )

    # Display assistant response
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": response
        }
    )

    with st.chat_message("assistant"):

        st.markdown(response)
