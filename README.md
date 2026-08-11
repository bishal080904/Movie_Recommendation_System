# 🎬 Movie Recommendation System

A complete **Content-Based Movie Recommendation System** built with **Python, Pandas, Scikit-learn, and Streamlit**.

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-App-red)](https://streamlit.io/)
[![Scikit-learn](https://img.shields.io/badge/Scikit--learn-ML-orange)](https://scikit-learn.org/)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)

## 🌟 Features

- 🎯 Content-based movie recommendations
- 🔎 Movie search
- 🧠 TF-IDF feature extraction
- 📐 Cosine similarity ranking
- 🎭 Uses genres, director, cast, keywords, and overview
- 🖥️ Interactive Streamlit web interface
- 📊 Sample dataset included
- 📥 Optional MovieLens dataset downloader
- 🧪 Automated tests with pytest
- 📓 Notebook-style demonstration
- 🚀 Ready for GitHub and Streamlit deployment

## 🖼️ How It Works

```text
Movie Dataset
      ↓
Data Cleaning
      ↓
Feature Engineering
      ↓
Combine Movie Metadata
      ↓
TF-IDF Vectorization
      ↓
Cosine Similarity
      ↓
Top-N Similar Movies
      ↓
Streamlit Web App
```

## 📁 Repository Structure

```text
Movie_Recommendation_System/
│
├── .github/
│   └── workflows/
│       └── tests.yml
│
├── data/
│   └── movies.csv
│
├── notebooks/
│   └── movie_recommendation_demo.py
│
├── scripts/
│   ├── build_model.py
│   └── download_dataset.py
│
├── src/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── recommender.py
│   └── utils.py
│
├── tests/
│   └── test_recommender.py
│
├── app.py
├── PROJECT_REPORT.md
├── README.md
├── requirements.txt
├── LICENSE
├── .gitignore
├── run.bat
└── run.sh
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Movie_Recommendation_System.git
cd Movie_Recommendation_System
```

### 2. Create a virtual environment

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

Linux/macOS:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

## ▶️ Run the Application

```bash
streamlit run app.py
```

Then open the local URL shown by Streamlit.

### Windows

You can also run:

```bat
run.bat
```

### Linux/macOS

```bash
chmod +x run.sh
./run.sh
```

## 🧠 Recommendation Algorithm

The project creates one combined text feature from:

- Genres
- Director
- Cast
- Keywords
- Movie overview

Example:

```text
science fiction adventure christopher nolan
leonardo dicaprio dream heist subconscious
```

The combined text is converted into numerical vectors using **TF-IDF**.

Cosine similarity is then used to calculate how similar movies are:

```text
similarity(A,B) = (A · B) / (||A|| × ||B||)
```

Movies with the highest similarity scores are returned as recommendations.

## 🎬 Example

Selecting:

```text
Inception
```

can produce recommendations such as:

```text
The Matrix
Interstellar
The Prestige
The Dark Knight
```

The exact results depend on the dataset.

## 📊 Dataset

A small dataset is included in:

```text
data/movies.csv
```

For a larger MovieLens dataset, run:

```bash
python scripts/download_dataset.py
```

The downloaded dataset is saved as:

```text
data/movies_full.csv
```

`movies_full.csv` is ignored by Git because large/generated datasets should not normally be committed to the repository.

## 🧪 Run Tests

```bash
pytest -q
```

GitHub Actions automatically runs the test suite whenever code is pushed or a pull request is opened.

## 📓 Notebook / Demo

A notebook-style Python demonstration is available at:

```text
notebooks/movie_recommendation_demo.py
```

You can copy its cells into Jupyter Notebook if you want to demonstrate the project academically.

## 📄 Project Report

See:

```text
PROJECT_REPORT.md
```

It contains:

- Abstract
- Objectives
- Technologies
- Methodology
- Advantages
- Limitations
- Future scope

## 💼 Resume Description

**Movie Recommendation System | Python, Pandas, Scikit-learn, Streamlit**

> Developed a content-based movie recommendation system using TF-IDF vectorization and cosine similarity. Engineered movie metadata from genres, cast, director, keywords, and descriptions to generate top-N recommendations. Built an interactive Streamlit application with movie search and recommendation features and implemented automated testing and GitHub Actions CI.

## 🚀 Future Improvements

- Collaborative filtering
- Hybrid recommendation system
- User ratings and watch history
- SVD / matrix factorization
- TMDB API integration
- Movie posters and trailers
- User authentication
- Recommendation explanations
- Deployment to Streamlit Community Cloud
- Database integration

## 👨‍💻 Author

**Bishal Panda**

If you find this project useful, consider giving the repository a ⭐.

## 📜 License

This project is licensed under the MIT License. See [LICENSE](LICENSE).
