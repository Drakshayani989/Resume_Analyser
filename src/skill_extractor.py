SKILLS = [
    "python", "machine learning", "deep learning", "nlp",
    "pandas", "numpy", "sql", "power bi", "excel",
    "data analysis", "streamlit"
]

def extract_skills(text):
    found = []

    for skill in SKILLS:
        if skill in text:
            found.append(skill)

    return found