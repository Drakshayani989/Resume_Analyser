from src.resume_parser import extract_text_from_pdf
from src.preprocess import clean_text
from src.skill_extractor import extract_skills
from src.scoring import calculate_score
from src.matching import process_job_description, match_skills

file_path = "data/sample_resume.pdf"

job_desc = """
python machine learning sql power bi data analysis pandas numpy
"""

# STEP 1
text = extract_text_from_pdf(file_path)

# STEP 2
cleaned = clean_text(text)

# STEP 3
skills = extract_skills(cleaned)

# STEP 4
score = calculate_score(skills)

# STEP 5 (JOB DESCRIPTION)
job_skills = process_job_description(job_desc)

# STEP 6 (MATCHING)
match_percent, matched, missing = match_skills(skills, job_skills)

print("\n===== RESUME ANALYZER =====")
print("Skills Found:", skills)
print("ATS Score:", score)
print("Match %:", match_percent)
print("Matched:", matched)
print("Missing:", missing)