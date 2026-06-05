# 🎬 Movie Recommender System

An AI-powered **Content-Based Movie Recommendation System** that suggests movies similar to a user's selected movie using **Natural Language Processing (NLP)** techniques and **Machine Learning**.

The system analyzes movie content such as **genres, keywords, cast, director, and overview**, then recommends the most similar movies along with their posters.

---

## 🌐 Live Demo

**Deployed Application:**
https://movie-recommender-system-uepndv9b9tndnfvvyncngw.streamlit.app/

---

## 📌 Problem Statement

With thousands of movies available across streaming platforms, users often spend more time searching for a movie than actually watching one.

This project solves that problem by providing personalized movie recommendations based on movie content.

---

## 🚀 Features

✅ Recommend Top 5 Similar Movies

✅ Dynamic Movie Poster Fetching using OMDb API

✅ Interactive Streamlit Web Interface

✅ Content-Based Filtering Approach

✅ Fast Recommendation using Precomputed Similarity Matrix

✅ Fully Deployed Online

---

## 🏗️ Project Architecture

```text
TMDB Dataset
      │
      ▼
Data Cleaning & Preprocessing
      │
      ▼
Feature Engineering
      │
      ▼
Tags Creation
      │
      ▼
Text Vectorization
(CountVectorizer)
      │
      ▼
Cosine Similarity Matrix
      │
      ▼
Movie Recommendation Engine
      │
      ▼
OMDb Poster Fetching
      │
      ▼
Streamlit Web Application
```

---

## 📂 Dataset

Dataset Used:

**TMDB 5000 Movies Dataset**

Files:

### movies.csv

Contains:

* Movie Title
* Genres
* Keywords
* Overview
* Language
* Popularity
* Revenue
* Budget

### credits.csv

Contains:

* Cast
* Crew
* Director Information

---

## ⚙️ Technologies Used

### Programming Language

* Python

### Libraries

* Pandas
* NumPy
* Scikit-Learn
* NLTK
* Requests
* Pickle
* Streamlit

### APIs

* OMDb API

### Deployment

* GitHub
* Git LFS
* Streamlit Community Cloud

---

## 🧠 Machine Learning Concepts Used

### Content-Based Filtering

Recommendations are generated based on movie attributes rather than user behavior.

### Feature Engineering

Extracted:

* Genres
* Keywords
* Top 3 Cast Members
* Director
* Overview

### Stemming

Used Porter Stemmer to convert words into root forms.

Example:

```text
Loved
Loving
Loves

↓

Love
```

### CountVectorizer

Converts textual movie information into numerical vectors.

Example:

```text
Movie A:
action hero war

Movie B:
action hero fight
```

Converted into:

```text
[1,1,1,0]
[1,1,0,1]
```

### Cosine Similarity

Measures similarity between movie vectors.

Higher similarity score = More relevant recommendation.

---

## 🎯 Recommendation Workflow

```text
User Selects Movie
        │
        ▼
Movie Index Found
        │
        ▼
Similarity Scores Retrieved
        │
        ▼
Top 5 Movies Selected
        │
        ▼
Poster URLs Fetched
        │
        ▼
Recommendations Displayed
```

---

## 📁 Project Structure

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

## 🔥 Challenges Faced

### 1. Data Preprocessing

The dataset contained nested JSON-like structures for:

* Genres
* Keywords
* Cast
* Crew

These had to be converted into usable features.

---

### 2. Feature Extraction

Extracting:

* Top 3 Actors
* Director Name

from complex nested structures.

---

### 3. Similarity Matrix Size

Generated similarity matrix size:

```text
176 MB
```

GitHub normal upload limit:

```text
100 MB
```

Solution:

```text
Git LFS
```

---

### 4. Poster Integration

Initially attempted TMDB poster fetching.

Later switched to:

```text
OMDb API
```

for easier integration.

---

### 5. Deployment

Managing large files and ensuring successful deployment on Streamlit Cloud.

---

## 📈 Future Improvements

* Collaborative Filtering
* Hybrid Recommendation System
* User Login & Authentication
* Watchlist Feature
* Movie Ratings
* Personalized Recommendations
* Deep Learning Based Embeddings
* Bollywood-Focused Recommendations

---

## 💡 What I Learned

* Data Cleaning
* Feature Engineering
* NLP Fundamentals
* CountVectorizer
* Cosine Similarity
* API Integration
* Streamlit Development
* Git & Git LFS
* Model Deployment
* End-to-End ML Project Development

---

## 📊 Results

✔ Successfully generated meaningful movie recommendations

✔ Integrated dynamic movie posters

✔ Built and deployed a complete ML web application

✔ Created a scalable recommendation pipeline

---

## 👨‍💻 Author

**Sujal Ramnani**

Passionate about Machine Learning, AI Applications, and Full-Stack Development.

---

## ⭐ If you like this project

Give this repository a star and feel free to contribute or suggest improvements.

