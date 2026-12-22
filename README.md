# Content-Based Movie Recommendation System

## Project Overview
This project implements a Content-Based Movie Recommendation System using the TMDB 5000 Movie Dataset. It recommends movies based on their overview, genres, keywords, cast, and director.

The system uses Natural Language Processing (NLP), CountVectorizer, and Cosine Similarity to identify movies with similar content.

## Project Objectives
- Build a content-based recommendation engine.
- Clean and combine movie metadata.
- Convert text data into numerical vectors.
- Calculate cosine similarity between movies.
- Recommend the top 5 similar movies.
- Develop an interactive Streamlit web application.

## Dataset
**Dataset:** TMDB 5000 Movie Dataset (Kaggle)

Files:
- tmdb_5000_movies.csv
- tmdb_5000_credits.csv

## Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- NLP
- CountVectorizer
- Cosine Similarity
- Streamlit
- Pickle
- Jupyter Notebook

## Project Workflow

### 1. Data Cleaning
- Merged movies and credits datasets.
- Selected relevant movie features.
- Extracted genres and keywords.
- Extracted top 3 cast members.
- Extracted director names.
- Handled missing values.
- Removed punctuation and converted text to lowercase.

### 2. Feature Engineering
Combined the following features into a single `tags` column:
- Overview
- Genres
- Keywords
- Cast
- Director

### 3. Text Vectorization
Used CountVectorizer with:
- Maximum features: 5000
- English stop words removal

### 4. Similarity Calculation
Used Cosine Similarity to calculate similarity scores between all movies.

**Similarity Matrix Shape:** 4806 × 4806

### 5. Recommendation Engine
Created a `recommend(title)` function that returns the top 5 similar movies based on the selected movie.

### 6. Model Serialization
Saved the following files using Pickle:
- count_vectorizer.pkl
- similarity.pkl
- movie_data.pkl

### 7. Streamlit Application
Developed an interactive web application where users can select a movie and receive five recommendations.

## Project Structure

```text
movie-recommendation-system/
│
├── dataset/
│   ├── tmdb_5000_movies.csv
│   └── tmdb_5000_credits.csv
│
├── models/
│   ├── count_vectorizer.pkl
│   ├── similarity.pkl
│   └── movie_data.pkl
│
├── notebooks/
│   └── movie_recommendation.ipynb
│
├── outputs/
│   └── movie_recommendation_app.png
│
├── app.py
├── requirements.txt
└── README.md
```

## How to Run the Project

### 1. Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run Streamlit Application

```bash
streamlit run app.py
```

## Expected Output
The application allows users to select a movie and displays the top 5 similar movie recommendations.

## Conclusion
This project demonstrates how Natural Language Processing and content-based filtering can be used to build a movie recommendation system. It combines movie metadata, applies text vectorization, calculates cosine similarity, and provides recommendations through an interactive Streamlit application.

## Author
**Divya Devikar**