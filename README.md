# 🎬 AI-Powered Movie Recommender System

> An intelligent Content-Based Movie Recommendation System built using Machine Learning, Natural Language Processing (NLP), Streamlit, and OMDb API.

🌐 **Live Demo:**
https://movie-recommender-system-uepndv9b9tndnfvvyncngw.streamlit.app/

---

# 🚀 Project Overview

Finding the perfect movie can be overwhelming with thousands of options available across streaming platforms.

This project solves that problem by recommending movies similar to the user's selected movie using **Content-Based Filtering**, **NLP**, and **Cosine Similarity**.

The system analyzes movie content such as:

* Genres
* Keywords
* Cast Members
* Director
* Movie Overview

and generates highly relevant recommendations.

---

# ✨ Features

## 🎯 Smart Movie Recommendations

* Recommends Top 5 Similar Movies
* Content-Based Filtering
* Cosine Similarity Based Ranking

---

## 🎥 Movie Details Card

Displays:

* Movie Poster
* IMDb Rating
* Release Year
* Runtime
* Language
* Genre
* Plot Summary

---

## ❤️ Favorites System

Users can save their favorite movies.

Example:

```text
❤️ Favorite Movies

Interstellar
Inception
Avatar
```

---

## 🕒 Recently Searched Movies

Stores previously searched movies during the session.

Example:

```text
🕒 Recently Searched

Avatar
Titanic
Interstellar
```

---

## 🎲 Surprise Me

Feeling confused?

Click:

```text
🎲 Surprise Me
```

and receive a random movie recommendation instantly.

---

## ▶ Watch Trailer

One-click YouTube trailer access.

Users can directly watch the trailer of any selected movie.

---

## 📊 Similarity Score

Every recommendation includes:

```text
Interstellar
Similarity: 94.2%
```

allowing users to understand recommendation confidence.

---

## ⭐ Top Rated Movies Sidebar

Quick access to popular movies:

* The Dark Knight
* Inception
* Interstellar
* Avatar
* The Avengers

---

## 🌐 OMDb API Integration

Real-time movie metadata:

* Posters
* Ratings
* Plot
* Runtime
* Language

is fetched dynamically from OMDb.

---

# 🧠 Machine Learning Workflow

```text
TMDB Dataset
      │
      ▼
Data Cleaning
      │
      ▼
Feature Engineering
      │
      ▼
Tags Creation
      │
      ▼
Text Preprocessing
      │
      ▼
Stemming
      │
      ▼
CountVectorizer
      │
      ▼
Movie Vectors
      │
      ▼
Cosine Similarity
      │
      ▼
Recommendation Engine
      │
      ▼
Streamlit Application
```

---

# 📂 Dataset Used

### TMDB 5000 Movies Dataset

Files:

### movies.csv

Contains:

* Movie Titles
* Genres
* Keywords
* Overview
* Popularity
* Revenue
* Budget

### credits.csv

Contains:

* Cast Information
* Crew Information
* Director Information

Total Movies:

```text
4800+
```

---

# ⚙️ Tech Stack

## Programming Language

* Python

## Data Processing

* Pandas
* NumPy

## Machine Learning

* Scikit-Learn

## NLP

* NLTK
* Porter Stemmer

## Recommendation Engine

* CountVectorizer
* Cosine Similarity

## Frontend

* Streamlit

## APIs

* OMDb API

## Deployment

* GitHub
* Git LFS
* Streamlit Cloud

---

# 🔍 How Recommendations Work

### Step 1

Extract important features:

* Genres
* Keywords
* Top 3 Actors
* Director
* Overview

---

### Step 2

Combine everything into a single Tags column.

Example:

```text
Action Adventure SciFi JamesCameron SamWorthington AlienPlanet
```

---

### Step 3

Apply NLP preprocessing:

* Lowercasing
* Tokenization
* Stemming

Example:

```text
Loved
Loving
Loves

↓

love
```

---

### Step 4

Convert text into vectors using CountVectorizer.

---

### Step 5

Calculate Cosine Similarity between all movies.

---

### Step 6

Return Top 5 most similar movies.

---

# 📁 Project Structure

```text
movie-recommender-system/
│
├── app.py
├── movies_dict.pkl
├── similarity.pkl
├── requirements.txt
├── README.md
│
└── datasets/
    ├── movies.csv
    └── credits.csv
```

---

# 🔥 Challenges Faced

### 1. Parsing Nested JSON Data

Columns such as:

* Genres
* Keywords
* Cast
* Crew

required preprocessing using:

```python
ast.literal_eval()
```

---

### 2. Feature Engineering

Extracting:

* Top 3 Actors
* Director Name

from complex structures.

---

### 3. Large Similarity Matrix

Generated file size:

```text
176 MB
```

GitHub Limit:

```text
100 MB
```

Solution:

```text
Git LFS
```

---

### 4. API Integration

Handling:

* Missing Posters
* Incorrect Movie Matches
* Dynamic Metadata Fetching

using OMDb API.

---

### 5. Deployment

Challenges:

* Large Files
* Streamlit Configuration
* GitHub Integration

---

# 📈 Future Enhancements

* Collaborative Filtering
* Hybrid Recommendation System
* Personalized Recommendations
* AI Movie Chatbot


Example:

```text
Recommend a movie about space exploration
```

---

# 🎓 Key Learnings

This project helped me gain hands-on experience in:

* Data Cleaning
* Feature Engineering
* NLP
* Recommendation Systems
* CountVectorizer
* Cosine Similarity
* API Integration
* Streamlit
* Git & Git LFS
* Deployment
* End-to-End Machine Learning Pipeline

---

# 📊 Results

✅ Built a complete end-to-end Movie Recommendation System

✅ Successfully deployed on Streamlit Cloud

✅ Integrated real-time movie metadata

✅ Added Favorites, History, Trailer, and Random Suggestion features

✅ Improved user experience through interactive UI

---

# 👨‍💻 Author

### Sujal Ramnani



Passionate about:

* Machine Learning
* NLP
* Recommendation Systems
* AI Applications
* Full Stack Development

---

# ⭐ Show Some Love

If you found this project useful:

⭐ Star this Repository

🍴 Fork this Repository

🚀 Feel free to contribute and improve the project
