<div align="center">

# 🎬 IMDB Movie Review Sentiment Analysis

**A Streamlit web app that classifies movie reviews as Positive or Negative using a Simple RNN trained on the IMDB dataset.**

<br>

<a href="https://imdb-movie-review-sentiment-analysis-simple-rn.streamlit.app/">
  <img src="https://img.shields.io/badge/🚀_Live_Demo-Open_App-bd93f9?style=for-the-badge&labelColor=282a36" alt="Live Demo" />
</a>

<br><br>

<img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python" />
<img src="https://img.shields.io/badge/TensorFlow-FF6F00?style=flat-square&logo=tensorflow&logoColor=white" alt="TensorFlow" />
<img src="https://img.shields.io/badge/Keras-D00000?style=flat-square&logo=keras&logoColor=white" alt="Keras" />
<img src="https://img.shields.io/badge/NLP-bd93f9?style=flat-square" alt="NLP" />
<img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white" alt="Streamlit" />

</div>

---

## 🔗 Live App

👉 **https://imdb-movie-review-sentiment-analysis-simple-rn.streamlit.app/**

## 📖 About

This project uses a **Simple RNN** on the IMDB movie review dataset to predict whether a review is positive or negative. A Streamlit app lets you type any review and get an instant prediction with a confidence score.

## ✨ Features

- Simple RNN model on the IMDB dataset (10,000-word vocabulary, 500-token reviews)
- Text preprocessing that tokenizes the review, maps words to integers with the IMDB word index, and pads every sequence to 500 tokens
- Streamlit interface: enter a review, click **Classify**, see the result and confidence
- Pre-trained model included, so no training is needed to run the app

## ⚙️ How It Works

1. **Input:** you type a movie review in the app
2. **Preprocessing:** the review is tokenized, converted to integers using the IMDB word index, and padded to 500 tokens
3. **Prediction:** the Simple RNN outputs a score between 0 and 1
4. **Result:** a score above 0.5 is labeled **Positive**, otherwise **Negative**

## 📁 Project Structure

```
├── main.py               # Streamlit app
├── simple_rnn_imdb.h5    # Pre-trained model
├── Simplernn.ipynb       # Model training notebook
├── prediction.ipynb      # Prediction and testing notebook
├── requirements.txt      # Dependencies
└── README.md
```

## 🛠️ Tech Stack

- **Language:** Python
- **Deep Learning:** TensorFlow / Keras (Simple RNN)
- **NLP:** IMDB dataset, word index, sequence padding
- **App:** Streamlit

## 💻 Run Locally

Requires **Python 3.10** (TensorFlow 2.15.0 supports Python 3.9 to 3.11).

```bash
git clone https://github.com/Namanvats24/IMDB-Movie-Review-Sentiment-Analysis-Simple-RNN-.git
cd IMDB-Movie-Review-Sentiment-Analysis-Simple-RNN-
conda create -n rnn python=3.10 -y
conda activate rnn
pip install -r requirements.txt
streamlit run main.py
```

Open http://localhost:8501, enter a movie review, and click **Classify**.

## 👤 Author

**Naman Vats**

[![GitHub](https://img.shields.io/badge/GitHub-Namanvats24-bd93f9?style=flat-square&logo=github&logoColor=white&labelColor=282a36)](https://github.com/Namanvats24)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Naman_Vats-ff79c6?style=flat-square&logo=linkedin&logoColor=white&labelColor=282a36)](https://www.linkedin.com/in/naman-vats-191954340)

---

<p align="center">⭐ If you like this project, give it a star! ⭐</p>
