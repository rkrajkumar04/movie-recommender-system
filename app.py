import streamlit as st
import pickle
import pandas as pd
import requests


# ---------------- FETCH POSTER ---------------- #

def fetch_poster(movie_name):

    movie_name = movie_name.replace(" ", "+")

    return f"https://via.placeholder.com/300x450.png?text={movie_name}"

# ---------------- RECOMMEND FUNCTION ---------------- #

def recommend(movie):

    movie_index = movies[movies['title'] == movie].index[0]

    distances = similarity[movie_index]

    movie_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommended_movies = []
    recommended_movies_poster = []

    for i in movie_list:

        movie_name = movies.iloc[i[0]].title

        recommended_movies.append(movie_name)

        # Fetch Poster
        recommended_movies_poster.append(fetch_poster(movie_name))

    return recommended_movies, recommended_movies_poster


# ---------------- LOAD DATA ---------------- #

movies_dict = pickle.load(open('movies_dict_reduced.pkl', 'rb'))

movies = pd.DataFrame(movies_dict)

similarity = pickle.load(open('similarity_reduced.pkl', 'rb'))


# ---------------- STREAMLIT UI ---------------- #

st.title("Movie Recommender System")


selected_movie_name = st.selectbox(
    "Select a Movie",
    movies['title'].values
)


if st.button('Recommend'):

    names, posters = recommend(selected_movie_name)

    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        st.text(names[0])
        st.image(posters[0])

    with col2:
        st.text(names[1])
        st.image(posters[1])

    with col3:
        st.text(names[2])
        st.image(posters[2])

    with col4:
        st.text(names[3])
        st.image(posters[3])

    with col5:
        st.text(names[4])
        st.image(posters[4])