import streamlit as st
import pandas as pd
import requests
import pickle


with open('movies.pkl', 'rb') as file:
    df_movies, similarity_matrix = pickle.load(file)

    def get_recommendations(title):
        index = df_movies[df_movies['title'] == title].index[0]
        distances = list(enumerate(similarity_matrix[index]))
        sorted_distances = sorted(distances, key=lambda x: x[1], reverse=True)[1:11]
        recommended_titles = [df_movies.iloc[i[0]]['title'] for i in sorted_distances]
        return recommended_titles
    

    def fetch_poster(movie_id):
        api_key = 'ca3d1c1437f59508f0eb90e5f82673b3'
        url = f'https://api.themoviedb.org/3/movie/{movie_id}?api_key={api_key}'
        response = requests.get(url)
        data = response.json()
        return "https://image.tmdb.org/t/p/w500/" + data['poster_path']
    

st.title('Movie Recommendation System')
selected_movie = st.selectbox('Select a movie', df_movies['title'].values)


if st.button('Show Recommendations'):
    recommendations = get_recommendations(selected_movie)
    st.write('Top 10 Recommendations:')

    recommended_movie_posters = []
    for movie in recommendations:
        movie_id = df_movies[df_movies['title'] == movie]['movie_id'].values[0]
        recommended_movie_posters.append(fetch_poster(movie_id))
    
    cols = st.columns(5)
    for idx, col in enumerate(cols):
        if idx < len(recommendations):
            with col:
                st.text(recommendations[idx])
                st.image(recommended_movie_posters[idx])
    cols = st.columns(5)
    for idx, col in enumerate(cols):
        if idx + 5 < len(recommendations):
            with col:
                st.text(recommendations[idx + 5])
                st.image(recommended_movie_posters[idx + 5])
# To run the app, use the command: streamlit run app.py