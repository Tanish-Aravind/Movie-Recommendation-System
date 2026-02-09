import streamlit as st
import pickle
import joblib

st.title("🎬 Movie Recommender System")

with open('movies.pkl', 'rb') as m:
    movies = pickle.load(m)

similarity = joblib.load('similarity.joblib')

def recommend(movie_name):
    movie_index = movies[movies['title'] == movie_name].index[0]
    distances = similarity[movie_index]

    movies_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommended_movies = []
    for i in movies_list:
        recommended_movies.append(movies.iloc[i[0]].title)

    return recommended_movies

movie_list = movies['title'].values
selected_movie = st.selectbox("Select a movie:", movie_list)

if st.button("Recommend"):
    st.subheader("Recommendations are:")
    for movie in recommend(selected_movie):
        st.write("👉", movie)
