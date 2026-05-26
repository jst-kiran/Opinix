# Opinix — AI-Powered Sentiment Analysis Web App

Opinix is a modern AI-powered sentiment analysis web application that analyzes movie or product reviews and predicts whether the sentiment is Positive or Negative using Machine Learning and Natural Language Processing (NLP).

The project integrates a trained Machine Learning model with a Flask-based web application to provide real-time sentiment predictions through an interactive and visually modern interface.

---

## Overview

Opinix allows users to enter reviews and instantly receive sentiment predictions based on the emotional tone of the text. The system uses NLP preprocessing, TF-IDF vectorization, and a trained classification model to analyze user input and determine sentiment.

This project demonstrates the complete workflow of an AI-powered web application — from data preprocessing and model training to deployment and frontend integration.

---

## Features

- Real-time sentiment prediction
- NLP-based text preprocessing
- Machine Learning classification
- Interactive modern UI
- Positive & Negative sentiment detection
- Flask backend integration
- Responsive frontend design
- Fast and lightweight prediction system

---

## Tech Stack

### Frontend
- HTML5
- CSS3
- JavaScript

### Backend
- Flask (Python)

### Machine Learning & NLP
- scikit-learn
- TF-IDF Vectorizer
- Logistic Regression / LinearSVC
- Natural Language Processing (NLP)

### Dataset
- IMDb Movie Reviews Dataset

---

## Project Structure

```bash
OPINIX/
│
├── Datasets/
│   └── IMDB Dataset.csv
│
├── Screenshots/
│
├── static/
│   └── style.css
│
├── templates/
│   └── index.html
│
├── .gitignore
├── app.py
├── model.pkl
├── vectorizer.pkl
└── sentiment_analysis.ipynb
