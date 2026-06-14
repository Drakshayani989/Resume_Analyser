# 📄 AI Resume Analyzer

An intelligent Resume Analyzer that extracts skills from resumes, compares them with job descriptions, and provides an ATS (Applicant Tracking System) score along with improvement suggestions using NLP techniques.

---

## 🚀 Project Overview

The AI Resume Analyzer helps automate resume screening by extracting meaningful information from resumes and matching it with job descriptions.

It analyzes:
- Skills present in the resume
- Match with job requirements
- ATS score based on skill coverage
- Missing skills and improvement suggestions

This project demonstrates Natural Language Processing (NLP) and basic Machine Learning concepts in a real-world HR use case.

---

## 🎯 Key Features

- 📄 Upload and read resume (PDF format)
- 🧠 Extract text from resume using PyMuPDF
- 🔍 NLP-based skill extraction
- 📊 ATS (Applicant Tracking System) scoring
- ⚖️ Resume vs Job Description matching
- 💡 Missing skills identification
- 📈 Resume improvement suggestions
- 🧩 Modular and scalable architecture

---

## 🛠️ Tech Stack

- Python 🐍
- PyMuPDF (fitz) – PDF parsing
- Pandas – Data handling
- NumPy – Numerical operations
- Scikit-learn – NLP similarity support
- Streamlit (optional) – Web interface
- Jupyter Notebook – Development & experimentation

---

## 📁 Project Structure


resume-analyzer/
│
├── data/
│ ├── sample_resume.pdf
│ └── job_description.txt
│
├── notebooks/
│ ├── 01_resume_extraction.ipynb
│ ├── 02_preprocessing.ipynb
│ ├── 03_skill_extraction.ipynb
│ ├── 04_ats_scoring.ipynb
│ └── 05_job_matching.ipynb
│
├── src/
│ ├── resume_parser.py
│ ├── preprocess.py
│ ├── skill_extractor.py
│ ├── scoring.py
│ ├── matcher.py
│
├── utils/
│ ├── config.py
│ ├── helpers.py
│
├── outputs/
│ ├── results.json
│ ├── logs.txt
│
├── app.py
├── requirements.txt
└── README.md


---

## ⚙️ Installation

### 1️⃣ Clone the repository
```bash
git clone https://github.com/your-username/resume-analyzer.git
cd resume-analyzer
2️⃣ Create virtual environment (optional but recommended)
python -m venv venv

Activate:

Windows:

venv\Scripts\activate

Mac/Linux:

source venv/bin/activate
3️⃣ Install dependencies
pip install -r requirements.txt
▶️ How to Run
📌 Option 1: Jupyter Notebook (Development Mode)
jupyter notebook

Run step-by-step notebooks inside /notebooks folder.

📌 Option 2: Streamlit App (Final Product)
streamlit run app.py
🧠 How It Works
User uploads resume (PDF)
Resume text is extracted using PyMuPDF
Text is cleaned and preprocessed
Skills are extracted using NLP keyword matching
Job description is analyzed for required skills
Resume is matched against job requirements
ATS score is calculated
Missing skills and suggestions are displayed
📊 Sample Output

Skills Found:

Python
Machine Learning
SQL
Pandas

ATS Score: 78%

Job Match: 65%

Missing Skills:

TensorFlow
Deep Learning
📈 System Architecture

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
Resume-Job Matching Engine
↓
Result Generation Layer
↓
UI Output

💡 Future Improvements
🔥 Upgrade to BERT-based semantic matching
🧠 Improve skill extraction using spaCy NER
🌐 Deploy full Streamlit web app
📊 Add multiple resume ranking system
🤖 AI-based resume feedback generator
📡 REST API version using Flask/FastAPI
📌 Use Cases
🎓 Students improving resumes
🏢 HR teams screening candidates
💼 Job seekers analyzing resume quality
📚 Learning NLP + ML concepts practically
👨‍💻 Author
Name: Your Name
Domain: Machine Learning | NLP | Data Science
Project Type: Resume Screening AI System
⭐ Support

If you like this project:

⭐ Star the repository
🍴 Fork it for improvements
🚀 Share with others
