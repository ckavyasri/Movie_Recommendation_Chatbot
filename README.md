# 🎬 MovieMate – Indian Movie Recommendation Chatbot

MovieMate is a movie recommendation chatbot built using Python and Streamlit. It helps users discover Indian movies based on their preferred language, genre, mood, and favourite movies.

The project currently supports five Indian film industries: Telugu, Tamil, Hindi, Malayalam, and Kannada.

## 🚀 Features

- Recommend movies based on language preferences.
- Discover movies by genre and mood.
- Find movies similar to a selected movie.
- Interactive chatbot interface using Streamlit.
- Content-based movie recommendations using TF-IDF and Cosine Similarity.
- Movie data preprocessing and cleaning.

## 🛠️ Technologies Used

- Python
- Pandas
- Scikit-learn
- Streamlit
- TF-IDF Vectorization
- Cosine Similarity
- Basic NLP and keyword matching

## 📁 Project Structure

```text
Movie_Recommendation_Chatbot/
│
├── app.py
├── chatbot.py
├── preprocessing.py
├── recommendation.py
├── data_loader.py
├── movies.csv
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Movie_Recommendation_Chatbot.git
```

### 2. Navigate to the project folder

```bash
cd Movie_Recommendation_Chatbot
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

Windows:

```bash
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in your browser, usually at:

`http://localhost:8501`

## 🧠 How It Works

1. Movie data is loaded from a CSV file using Pandas.
2. Data preprocessing handles missing values and duplicate records.
3. Movie information is combined into features.
4. TF-IDF converts textual movie features into numerical vectors.
5. Cosine Similarity measures the similarity between movies.
6. The chatbot identifies basic user preferences through keyword matching.
7. Streamlit displays recommendations through an interactive chat interface.

## 📊 Dataset

The starter dataset contains Indian movies from five languages:

- Telugu
- Tamil
- Hindi
- Malayalam
- Kannada

Each movie includes its title, language, industry, genre, release year, overview, and mood.

## 🔮 Future Improvements

- Integrate an LLM API for more natural conversations.
- Expand the movie dataset.
- Add personalized movie recommendations.
- Integrate an external movie database API.
- Improve natural language understanding.
- Add movie posters and detailed movie information.

## 👩‍💻 Author

Developed as a learning project to explore Python, NLP, recommendation systems, and AI-powered conversational applications.

---

⭐ If you find this project interesting, feel free to explore the repository!