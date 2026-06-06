import streamlit as st
import pickle
import pandas as pd
import requests
import urllib.parse

# ----------------------------
# Load Data
# ----------------------------

movies_dict = pickle.load(open('movies_dict.pkl', 'rb'))
movies = pd.DataFrame(movies_dict)

similarity = pickle.load(open('similarity.pkl', 'rb'))

# ----------------------------
# OMDb API Key
# ----------------------------

API_KEY = "41985792"

# ----------------------------
# Fetch Poster
# ----------------------------

def fetch_poster(movie_name):

    url = f"http://www.omdbapi.com/?t={movie_name}&apikey={API_KEY}"

    data = requests.get(url).json()

    if (
        data.get("Response") == "True"
        and data.get("Poster") != "N/A"
    ):
        return data.get("Poster")

    return "https://via.placeholder.com/300x450?text=No+Poster"


# ----------------------------
# Movie Details
# ----------------------------

def fetch_movie_details(movie_name):

    url = f"http://www.omdbapi.com/?t={movie_name}&apikey={API_KEY}"

    data = requests.get(url).json()

    return data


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
    similarity_scores = []

    for movie in movies_list:

        movie_title = movies.iloc[movie[0]]['title']

        recommended_movies.append(movie_title)

        recommended_posters.append(
            fetch_poster(movie_title)
        )

        similarity_scores.append(
            round(movie[1] * 100, 2)
        )

    return recommended_movies, recommended_posters, similarity_scores

# ----------------------------
# Streamlit UI
# ----------------------------

st.set_page_config(
    page_title="Movie Recommender System",
    page_icon="🎬",
    layout="wide"
)
if "favorites" not in st.session_state:
    st.session_state.favorites = []

if "history" not in st.session_state:
    st.session_state.history = []

st.sidebar.subheader("⭐ Top Rated Movies")

top_movies = [
    "The Dark Knight",
    "Inception",
    "Interstellar",
    "Avatar",
    "The Avengers"
]
st.sidebar.markdown("---")
st.sidebar.subheader("❤️ Favorite Movies")

if len(st.session_state.favorites) == 0:
    st.sidebar.write("No favorites yet")
else:
    for movie in st.session_state.favorites:
        st.sidebar.write(movie)
st.sidebar.markdown("---")
st.sidebar.metric(
    "🎬 Total Movies",
    len(movies)
)

for movie in top_movies:
    st.sidebar.write(movie)
st.sidebar.markdown("---")
st.sidebar.subheader("🕒 Recently Searched")

for movie in reversed(st.session_state.history[-5:]):
    st.sidebar.write(movie)

# =====================
# MAIN PAGE
# =====================

st.title("🎬 Movie Recommender System")
selected_movie_name = st.selectbox(
    "🔍 Search Movie",
    sorted(movies['title'].values)
)
if st.button("🎲 Surprise Me"):

    random_movie = movies.sample(1)['title'].values[0]

    random_details = fetch_movie_details(random_movie)

    st.subheader("🎲 Random Movie Suggestion")

    col1, col2 = st.columns([1,2])

    with col1:
        st.image(random_details["Poster"], width=250)

    with col2:
        st.write(f"🎬 {random_movie}")
        st.write(f"⭐ {random_details.get('imdbRating','N/A')}")
        st.write(random_details.get('Plot','N/A'))

details = fetch_movie_details(selected_movie_name)

# ----------------------------
# Movie Details Card
# ----------------------------

details = fetch_movie_details(selected_movie_name)

if details.get("Response") == "True":

    st.subheader("🎥 Movie Details")

    col1, col2 = st.columns([1, 2])

    with col1:
        poster_url = details.get("Poster")

        if poster_url and poster_url != "N/A":
            st.image(poster_url, width=300)
        else:
            st.image(
                "https://via.placeholder.com/300x450?text=No+Poster",
                width=300
            )

    with col2:

        st.markdown(f"### {details.get('Title')}")

        st.write(f"⭐ IMDb Rating: {details.get('imdbRating', 'N/A')}")
        st.write(f"📅 Year: {details.get('Year', 'N/A')}")
        st.write(f"🎭 Genre: {details.get('Genre', 'N/A')}")
        st.write(f"⏱ Runtime: {details.get('Runtime', 'N/A')}")
        st.write(f"🌍 Language: {details.get('Language', 'N/A')}")

        st.write("### Plot")
        st.write(details.get("Plot", "N/A"))

        query = urllib.parse.quote(
            f"{selected_movie_name} official trailer"
        )

        trailer_url = (
            f"https://www.youtube.com/results?search_query={query}"
        )

        st.link_button(
            "▶ Watch Trailer",
            trailer_url
        )

        if st.button("❤️ Add to Favorites"):

            if selected_movie_name not in st.session_state.favorites:
                st.session_state.favorites.append(selected_movie_name)
                st.success(f"{selected_movie_name} added to favorites!")
            else:
                st.warning("Movie already in favorites")

# ----------------------------
# Recommendations
# ----------------------------

if st.button("Recommend"):

    names, posters, scores = recommend(selected_movie_name)

    st.subheader("🔥 Recommended Movies")

    cols = st.columns(len(names))
    if selected_movie_name not in st.session_state.history:
        st.session_state.history.append(selected_movie_name)

    names, posters, scores = recommend(selected_movie_name)

    for i in range(len(names)):

        with cols[i]:

            if posters[i] and posters[i] != "N/A":
                st.image(
                    posters[i],
                    use_container_width=True
                )
            else:
                st.image(
                    "https://via.placeholder.com/300x450?text=No+Poster",
                    use_container_width=True
                )

            st.markdown(
                f"""
                <center>
                <b>{names[i]}</b><br><br>
                📊 Similarity: {scores[i]}%
                </center>
                """,
                unsafe_allow_html=True
            )



