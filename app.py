import streamlit as st
import pickle
import pandas as pd
import requests

# ----------------------------
# Load Data
# ----------------------------

movies_dict = pickle.load(open('movies_dict.pkl', 'rb'))
movies = pd.DataFrame(movies_dict)

similarity = pickle.load(open('similarity.pkl', 'rb'))

# ----------------------------
# OMDb API Key
# ----------------------------

API_KEY = "http://www.omdbapi.com/?i=tt3896198&apikey=41985792"   # apni key yahan daalo

# ----------------------------
# Fetch Poster
# ----------------------------

def fetch_poster(movie_name):

    url = f"http://www.omdbapi.com/?t={movie_name}&apikey=41985792"

    data = requests.get(url).json()

    print(movie_name)
    print(data)

    if data.get("Response") == "True":
        return data.get("Poster")

    return None


# ----------------------------
# Recommend Function
# ----------------------------

def recommend(movie_name):

    movie_index = movies[movies['title'] == movie_name].index[0]

    distances = similarity[movie_index]

    movies_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommended_movies = []
    recommended_posters = []

    for i in movies_list:

        movie_title = movies.iloc[i[0]]['title']

        recommended_movies.append(movie_title)
        recommended_posters.append(
            fetch_poster(movie_title)
        )

    return recommended_movies, recommended_posters


# ----------------------------
# Streamlit UI
# ----------------------------

st.set_page_config(
    page_title="Movie Recommender System",
    page_icon="🎬",
    layout="wide"
)

st.title("🎬 Movie Recommender System")

selected_movie_name = st.selectbox(
    "Select a Movie",
    movies['title'].values
)

if st.button("Recommend"):

    names, posters = recommend(selected_movie_name)

    cols = st.columns(5)

    for i in range(5):
        with cols[i]:
            st.image(posters[i], use_container_width=True)
            st.markdown(
                f"<center><b>{names[i]}</b></center>",
                unsafe_allow_html=True
            )