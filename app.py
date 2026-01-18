import pickle
import streamlit as st
import requests

############design###########
st.markdown("""
<style>

/* Full App Background */
.stApp {
    background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
    font-family: 'Segoe UI', sans-serif;
}

/* Main Card */
.block-container {
    background: rgba(0, 0, 0, 0.55);
    padding: 2rem;
    border-radius: 18px;
}

/* Title */
h1 {
    color: #ffffff;
    text-align: center;
    letter-spacing: 1px;
}

/* Labels */
label {
    color: #f1f1f1 !important;
    font-weight: 500;
}

/* Button Styling */
.stButton > button {
    background: linear-gradient(45deg, #ff416c, #ff4b2b);
    color: white;
    border-radius: 25px;
    padding: 12px 30px;
    font-size: 16px;
    border: none;
    transition: 0.3s ease-in-out;
}

.stButton > button:hover {
    transform: scale(1.05);
    box-shadow: 0px 10px 20px rgba(255, 75, 75, 0.4);
}

/* Movie Titles */
.stText {
    color: white;
    font-weight: 600;
    text-align: center;
}

/* Poster Image */
img {
    border-radius: 15px;
    box-shadow: 0px 8px 20px rgba(0,0,0,0.7);
    transition: 0.3s ease;
}

img:hover {
    transform: scale(1.05);
}

</style>
""", unsafe_allow_html=True)

#####design#############

def fetch_poster(movie_id):
    url = "https://api.themoviedb.org/3/movie/{}?api_key=8265bd1679663a7ea12ac168da84d2e8&language=en-US".format(movie_id)
    data = requests.get(url)
    data = data.json()
    poster_path = data['poster_path']
    full_path = "https://image.tmdb.org/t/p/w500/" + poster_path
    return full_path

def recommend(movie):
    index = movies[movies['title'] == movie].index[0]
    distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])
    recommended_movie_names = []
    recommended_movie_posters = []
    for i in distances[1:6]:
        # fetch the movie poster
        movie_id = movies.iloc[i[0]].movie_id
        recommended_movie_posters.append(fetch_poster(movie_id))
        recommended_movie_names.append(movies.iloc[i[0]].title)

    return recommended_movie_names,recommended_movie_posters


st.header('Movie Recommender System')
movies = pickle.load(open('movie_list.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))


movie_list = movies['title'].values
selected_movie = st.selectbox(
    "Type or select a movie from the dropdown",
    movie_list
)

if st.button('Show Recommendation'):
    recommended_movie_names,recommended_movie_posters = recommend(selected_movie)
    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        st.text(recommended_movie_names[0])
        st.image(recommended_movie_posters[0])
    with col2:
        st.text(recommended_movie_names[1])
        st.image(recommended_movie_posters[1])

    with col3:
        st.text(recommended_movie_names[2])
        st.image(recommended_movie_posters[2])
    with col4:
        st.text(recommended_movie_names[3])
        st.image(recommended_movie_posters[3])
    with col5:
        st.text(recommended_movie_names[4])
        st.image(recommended_movie_posters[4])





