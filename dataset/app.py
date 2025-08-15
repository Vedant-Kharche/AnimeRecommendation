import streamlit as st
import pickle

# Load model
with open('nn_model.pkl', 'rb') as f:
    nn_model = pickle.load(f)

with open('anime_features.pkl', 'rb') as f:
    anime_features, anime_titles = pickle.load(f)

import numpy as np

st.title("Anime Recommendation System")

selected_anime = st.selectbox("Choose an anime you like:", anime_titles)
top_n = st.slider("How many recommendations?", 1, 10, 5)

def recommend_anime_nn(title, top_n=5):
    idx = np.where(anime_titles == title)[0][0]
    distances, indices = nn_model.kneighbors([anime_features[idx]])
    recommended_titles = anime_titles[indices[0][1:top_n+1]]
    return recommended_titles

if st.button("Recommend"):
    recommendations = recommend_anime_nn(selected_anime, top_n)
    st.write("Recommended Anime:")
    for anime in recommendations:
        st.write(anime)
