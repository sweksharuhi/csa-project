# 🧠 Text Summarizer AI

A beginner-friendly Python project that summarizes text using **frequency-based extractive summarization**.
This application provides both a **GUI (Tkinter)** and a **Terminal (CLI)** interface.

## 🚀 Features

- 🖥 GUI-based application (Tkinter)
- 💻 Terminal-based version
- ✂️ Adjustable summary length (Short / Medium / Long)
- 📂 Load text from `.txt` file
- 📋 Copy summary option
- 🧹 Clear input/output option
- ⚡ Fast and works offline

## 📁 Project Structure

text_summarizer_ai/

│── summarizer.py ← Core summarization logic
│── terminal_app.py ← Terminal (CLI) version
│── gui_app.py ← Tkinter GUI version
│── ai_article.txt ← Sample input text
│── requirements.txt ← Dependencies
│── README.md ← Project documentation

## ⚙️ Requirements

- Python 3.7 or higher
- Required libraries:
  1) nltk (Natural Language Tool Kit)
  2) sumy
  3) gensim
  4) spacy
  5) scikit-learn
  6) transformers
  7) torch/tensorflow
  8) sentencepiece
  9) flask
  10) gradio
  
## ▶️ How to Run

### 🔹 Run GUI Version

```bash
python gui_app.py
```

### 🔹 Run Terminal Version

```bash
python terminal_app.py
```
## 🧪 Example Input

```
Artificial Intelligence is transforming the modern world. It is widely used in healthcare, education, and business. AI helps machines learn from data and improve decision-making. However, it also raises concerns about privacy and job loss. Therefore, AI must be used responsibly.
```

## 🧠 How It Works

This project uses **extractive summarization**, which means:

- It analyzes word frequency in the text
- Scores sentences based on importance
- Selects the most relevant sentences
- Generates a concise summary

## ⚠️ Limitations

- Works best with multi-sentence input
- Cannot summarize a single sentence effectively
- Does not generate new sentences (not abstractive AI)

## 🔮 Future Improvements

- Add AI-based models (BERT, T5, BART)
- Convert into web application (Streamlit)
- Improve UI/UX design
- Add support for PDF/DOCX files

## 👨‍💻 Author

Sweksha Ruhi
25BCE11097
Btech cse

## 📌 Note

This project is for educational purposes and demonstrates basic Natural Language Processing (NLP) techniques using Python.
