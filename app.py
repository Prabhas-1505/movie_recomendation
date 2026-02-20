import pickle
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Movie Recommender", layout="centered")
st.header("🎬 Movie Recommendation System")

# Load movie list and similarity matrix
with open('artificates/movie_list.pkl', 'rb') as f:
    movie_dict = pickle.load(f)

with open('artificates/similarity.pkl', 'rb') as f:
    similarity = pickle.load(f)

# Convert dictionary to DataFrame (if needed)
if isinstance(movie_dict, dict):
    movie_data = pd.DataFrame(movie_dict)
else:
    movie_data = movie_dict  # Already a DataFrame

# Extract movie titles
movie_list = movie_data['title'].tolist()

# UI: Movie selector
selected_movie = st.selectbox('🎥 Type or select a movie to get recommendations:', movie_list)

# Recommendation logic
def recommend(movie):
    index = movie_data[movie_data['title'] == movie].index[0]
    distances = similarity[index]
    movie_indices = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]
    return movie_data['title'].iloc[[i[0] for i in movie_indices]]

# Show recommendations
if st.button('Show Recommendations'):
    st.subheader("📽️ Recommended Movies:")
    for title in recommend(selected_movie):
        st.write(f"👉 {title}")
