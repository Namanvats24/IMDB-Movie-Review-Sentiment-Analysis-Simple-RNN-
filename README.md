<div align="center">

# 🎬 IMDB Movie Review Sentiment Analysis

**A deep learning web app that classifies movie reviews as positive or negative using a Simple RNN, built with TensorFlow/Keras and Streamlit.**

<br>

<img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python" />
<img src="https://img.shields.io/badge/TensorFlow-FF6F00?style=flat-square&logo=tensorflow&logoColor=white" alt="TensorFlow" />
<img src="https://img.shields.io/badge/Keras-D00000?style=flat-square&logo=keras&logoColor=white" alt="Keras" />
<img src="https://img.shields.io/badge/NLP-bd93f9?style=flat-square&logoColor=white" alt="NLP" />
<img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white" alt="Streamlit" />

</div>

---

## 📖 About

This project trains a **Simple RNN** on the IMDB movie review dataset to predict whether a review is positive or negative. A Streamlit web app lets users type in any review and get an instant sentiment prediction.

## ✨ Features

- Simple RNN model trained on the IMDB dataset
- Text preprocessing pipeline that:
  - tokenizes the review text
  - maps words to integers using the IMDB word index
  - pads every sequence to 500 tokens
- Interactive Streamlit app: enter a review, get an instant prediction

## ⚙️ How It Works

1. **Input:** the user types a movie review in the Streamlit app
2. **Preprocessing:** the review is tokenized, converted to integers with the IMDB word index, and padded to 500 tokens
3. **Prediction:** the trained Simple RNN outputs a sentiment score
4. **Result:** the app shows whether the review is **positive** or **negative**

## 🛠️ Tech Stack

- **Language:** Python
- **Deep Learning:** TensorFlow / Keras (Simple RNN)
- **NLP:** IMDB dataset, word index, sequence padding
- **App:** Streamlit

## 💻 How to Run Locally

```bash
git clone https://github.com/Namanvats24/IMDB-Movie-Review-Sentiment-Analysis-Simple-RNN-.git
cd IMDB-Movie-Review-Sentiment-Analysis-Simple-RNN-
pip install -r requirements.txt
streamlit run main.py
```

## 👤 Author

**Naman Vats**

[![GitHub](https://img.shields.io/badge/GitHub-Namanvats24-bd93f9?style=flat-square&logo=github&logoColor=white&labelColor=282a36)](https://github.com/Namanvats24)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Naman_Vats-ff79c6?style=flat-square&logo=linkedin&logoColor=white&labelColor=282a36)](https://www.linkedin.com/in/naman-vats-191954340)

---

<p align="center">⭐ If you like this project, give it a star! ⭐</p>
