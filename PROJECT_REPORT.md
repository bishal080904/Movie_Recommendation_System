# Movie Recommendation System — Project Report

## Abstract
This project implements a content-based movie recommendation system. It analyzes movie metadata and recommends movies that are similar to a selected title.

## Objectives
- Build an end-to-end recommendation pipeline.
- Clean and combine movie metadata.
- Convert text metadata into TF-IDF vectors.
- Calculate cosine similarity.
- Present recommendations through an interactive web application.

## Technologies
- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit

## Methodology
1. Load movie metadata.
2. Handle missing values.
3. Combine genres, director, cast, keywords, and overview.
4. Apply TF-IDF vectorization.
5. Compute cosine similarity between movies.
6. Rank movies by similarity.
7. Display the top-N recommendations.

## Advantages
- Simple and interpretable.
- No user history is required.
- Fast for small and medium-sized datasets.
- Easy to extend with additional metadata.

## Limitations
- It is primarily content-based, so it does not learn individual user taste.
- Recommendations depend on the quality of metadata.
- The sample dataset is intentionally small.

## Future Scope
A production-grade version can combine this content model with collaborative filtering, user ratings, popularity, recency, and an external movie database API.
