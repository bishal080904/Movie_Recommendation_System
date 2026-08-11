import streamlit as st
from src.data_loader import load_movies
from src.recommender import MovieRecommender
from src.utils import format_genres, truncate

st.set_page_config(
    page_title="Movie Recommendation System",
    page_icon="🎬",
    layout="wide"
)

@st.cache_resource
def get_recommender():
    movies = load_movies()
    return MovieRecommender(movies)

recommender = get_recommender()
movies = recommender.movies

st.title("🎬 Movie Recommendation System")
st.caption("Content-based recommendations powered by TF-IDF and cosine similarity.")

with st.sidebar:
    st.header("About")
    st.write(
        "Select a movie and get recommendations based on genres, "
        "director, cast, keywords, and description."
    )
    st.divider()
    st.write(f"Movies loaded: **{len(movies)}**")

tab1, tab2 = st.tabs(["🎯 Recommendations", "🔎 Search"])

with tab1:
    titles = movies["title"].tolist()
    selected = st.selectbox("Choose a movie", titles)

    col1, col2 = st.columns([3, 1])
    with col1:
        st.subheader(selected)
    with col2:
        n = st.slider("Number of results", 3, 12, 6)

    if st.button("✨ Recommend Movies", type="primary"):
        try:
            results = recommender.recommend(selected, n=n)
            st.subheader("Recommended for you")

            cols = st.columns(3)
            for i, (_, movie) in enumerate(results.iterrows()):
                with cols[i % 3]:
                    st.markdown(f"### {movie['title']}")
                    st.write(f"**Genres:** {format_genres(movie['genres'])}")
                    if movie["director"]:
                        st.write(f"**Director:** {movie['director']}")
                    st.write(truncate(movie["overview"]))
                    st.progress(
                        min(max(float(movie["similarity_score"]), 0.0), 1.0),
                        text=f"Similarity: {movie['similarity_score']:.1%}"
                    )
        except ValueError as exc:
            st.error(str(exc))

with tab2:
    query = st.text_input("Search for a movie", placeholder="e.g. Batman, Matrix, Harry")
    if query:
        results = recommender.search(query)
        if results.empty:
            st.warning("No movies found.")
        else:
            for _, movie in results.iterrows():
                st.markdown(f"### {movie['title']}")
                st.write(f"**Genres:** {format_genres(movie['genres'])}")
                st.write(truncate(movie["overview"]))
                st.divider()

st.divider()
st.subheader("⭐ Popular / Featured Movies")
featured = recommender.popular(6)
for _, movie in featured.iterrows():
    st.write(f"**{movie['title']}** — {format_genres(movie['genres'])}")

st.caption("Academic project • Python • Pandas • Scikit-learn • Streamlit")
