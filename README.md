# 📄 AI Resume Analyzer

An intelligent Resume Analyzer that extracts skills from resumes, compares them with job descriptions, and provides an ATS (Applicant Tracking System) score along with improvement suggestions using Natural Language Processing (NLP).

---

## 🚀 Project Overview

The **AI Resume Analyzer** automates resume screening by extracting meaningful information from resumes and matching it with job descriptions.

It analyzes:

- 📌 Skills present in the resume  
- 📌 Match with job description  
- 📌 ATS (Applicant Tracking System) score  
- 📌 Missing skills identification  
- 📌 Improvement suggestions  

This project demonstrates real-world **NLP + Machine Learning application in HR tech domain**.

---

## 🎯 Key Features

- 📄 Upload and parse PDF resumes  
- 🧠 Extract text using PyMuPDF (fitz)  
- 🔍 NLP-based skill extraction  
- 📊 ATS score calculation  
- ⚖️ Resume vs Job Description matching  
- 💡 Missing skills detection  
- 📈 Smart improvement suggestions  
- 🧩 Modular and scalable architecture  

---

## 🛠️ Tech Stack

- 🐍 Python  
- 📄 PyMuPDF (fitz) – PDF parsing  
- 🐼 Pandas – Data handling  
- 🔢 NumPy – Numerical operations  
- 🤖 Scikit-learn – NLP similarity & ML utilities  
- 🌐 Streamlit (optional) – Web interface  
- 📓 Jupyter Notebook – Development & experimentation  

---

## 📁 Project Structure

```text
resume-analyzer/
│
├── data/
│   ├── sample_resume.pdf
│   └── job_description.txt
│
├── notebooks/
│   ├── 01_resume_extraction.ipynb
│   ├── 02_preprocessing.ipynb
│   ├── 03_skill_extraction.ipynb
│   ├── 04_ats_scoring.ipynb
│   └── 05_job_matching.ipynb
│
├── src/
│   ├── resume_parser.py
│   ├── preprocess.py
│   ├── skill_extractor.py
│   ├── scoring.py
│   ├── matcher.py
│
├── utils/
│   ├── config.py
│   └── helpers.py
│
├── outputs/
│   ├── results.json
│   └── logs.txt
│
├── app.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### 1️⃣ Clone the repository

```bash
git clone https://github.com/your-username/resume-analyzer.git
cd resume-analyzer
```

---

### 2️⃣ Create virtual environment (optional)

```bash
python -m venv venv
```

Activate:

**Windows**
```bash
venv\Scripts\activate
```

**Mac/Linux**
```bash
source venv/bin/activate
```

---

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ How to Run

### 📌 Option 1: Jupyter Notebook (Development Mode)

```bash
jupyter notebook
```

Run notebooks inside `/notebooks` step-by-step.

---

### 📌 Option 2: Streamlit App (Final Product)

```bash
streamlit run app.py
```

---

## 🧠 How It Works

1. User uploads resume (PDF)  
2. Text extracted using PyMuPDF  
3. Text cleaning & preprocessing  
4. Skills extracted using NLP keyword matching  
5. Job description analyzed  
6. Resume-job matching performed  
7. ATS score calculated  
8. Missing skills identified  
9. Results displayed in UI  

---

## 📊 Sample Output

**Skills Found:**
- Python  
- Machine Learning  
- SQL  
- Pandas  

**ATS Score:** 78%  
**Job Match:** 65%  

**Missing Skills:**
- TensorFlow  
- Deep Learning  

---

## 📈 System Architecture

```text
User Input (Resume + Job Description)
        ↓
PDF Text Extraction
        ↓
Text Preprocessing
        ↓
NLP Skill Extraction
        ↓
ATS Scoring Engine
        ↓
Resume Matching Engine
        ↓
Result Generation
        ↓
UI Output
```

---

## 💡 Future Improvements

- 🚀 BERT-based semantic matching  
- 🧠 Improved skill extraction using spaCy NER  
- 🌐 Full Streamlit deployment  
- 📊 Multi-resume ranking system  
- 🤖 AI-based resume feedback generator  
- 🔗 REST API using FastAPI  

---

## 📌 Use Cases

- 🎓 Students improving resumes  
- 🏢 HR teams automating screening  
- 💼 Job seekers optimizing profiles  
- 📚 NLP/ML learning project  

---

## 👨‍💻 Author

- **Name:** Drakshayani Kinjarapu  
- **Domain:** Machine Learning | NLP | Data Science  
- **Project Type:** AI Resume Screening System  

---

## ⭐ Support

If you like this project:

- ⭐ Star the repository  
- 🍴 Fork it  
- 🚀 Share it with others  
