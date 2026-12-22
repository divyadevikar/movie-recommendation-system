import streamlit as st
import pandas as pd
import pickle
import os

# Page configuration
st.set_page_config(
    page_title="Movie Recommendation System",
    page_icon="🎬",
    layout="wide"
)

# Load saved models
@st.cache_resource
def load_models():
    with open("models/similarity.pkl", "rb") as file:
        similarity = pickle.load(file)

    with open("models/movie_data.pkl", "rb") as file:
        movies = pickle.load(file)

    return similarity, movies


similarity, movies = load_models()


# Recommendation function
def recommend(movie_name):

    movie_index = movies[
        movies["title"].str.lower() == movie_name.lower()
    ].index

    if len(movie_index) == 0:
        return []

    movie_index = movie_index[0]

    distances = similarity[movie_index]

    movie_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommendations = []

    for i in movie_list:
        recommendations.append(movies.iloc[i[0]]["title"])

    return recommendations


# Application UI
st.title("🎬 Movie Recommendation System")

st.write(
    "Discover movies similar to your favourite movies "
    "using Content-Based Filtering."
)

movie_list = movies["title"].tolist()

selected_movie = st.selectbox(
    "Select a movie you like:",
    movie_list
)

if st.button("Recommend Movies"):

    recommendations = recommend(selected_movie)

    st.subheader("🎥 Recommended Movies")

    if recommendations:
        for index, movie in enumerate(recommendations, start=1):
            st.success(f"{index}. {movie}")
    else:
        st.warning("No recommendations found.")