# 📚 Plagiarism Detector (with MCDM + Grammar & Readability)

A web application to check **plagiarism** and **writing quality**.  
Built using **Flask + SQLAlchemy + Bootstrap** with multiple plagiarism algorithms and grammar analysis.

---

## ✨ Features

- 🔑 **User Authentication** (Register, Login, Logout)
- 📤 **Upload `.txt`, `.docx`, `.pdf`** or Paste Text
- 🔎 **Plagiarism Detection Algorithms**
  - Rabin-Karp
  - N-Gram Jaccard
  - Cosine Similarity (TF-IDF)
- ⚖️ **MCDM Ranking** → finds best algorithm based on speed + memory + accuracy
- 📝 **Grammar & Readability**
  - Grammar corrections using TextBlob
  - Readability score (Flesch Reading Ease)
- 📊 **History Dashboard**
  - View past analysis reports
  - Compare results & grammar issues
- 🎨 **Attractive UI/UX**
  - Bootstrap + custom CSS + animations
 
  plagiarism-detector/
│── backend/ # Flask backend
│ ├── app.py
│ ├── models.py
│ ├── rabin_karp.py
│ ├── cosine_sim.py
│ ├── ngram.py
│ ├── utils_preprocess.py
│ ├── text_extraction.py
│ ├── grammar_check.py
│ └── ...
│
│── frontend/ # Templates + static files
│ ├── templates/
│ │ ├── base.html
│ │ ├── login.html
│ │ ├── register.html
│ │ ├── dashboard.html
│ │ ├── upload.html
│ │ └── view_report.html
│ └── static/
│ ├── css/
│ └── js/
│
│── requirements.txt # Dependencies
│── README.md
│── .gitignore


---

## 🚀 How to Run Locally

1. Clone repo:
   ```bash
   git clone https://github.com/radhabhandare/Plagiarism-detector.git
   cd Plagiarism-detector
 Create and activate virtual environment:

python -m venv venv
.\venv\Scripts\Activate.ps1   # for PowerShell

Install requirements:

pip install -r requirements.txt

Download TextBlob corpora (grammar check):

python -m textblob.download_corpora
\Run the backend:

cd backend
python app.py

Open browser:

---

🛠️ Tech Stack

Frontend → HTML, CSS, Bootstrap, JS
Backend → Flask, SQLAlchemy, Flask-Login
Algorithms → Rabin-Karp, N-Gram, Cosine Similarity, MCDM
Grammar → TextBlob, textstat
Database → SQLite


