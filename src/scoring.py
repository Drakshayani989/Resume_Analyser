from src.skill_extractor import SKILLS

def calculate_score(found_skills):
    score = (len(found_skills) / len(SKILLS)) * 100
    return round(score, 2)