def process_job_description(job_desc):
    """
    Convert job description text into skill list
    """
    return job_desc.lower().split()


def match_skills(resume_skills, job_skills):

    matched = list(set(resume_skills).intersection(set(job_skills)))
    missing = list(set(job_skills) - set(resume_skills))

    match_percent = 0

    if len(job_skills) > 0:
        match_percent = (len(matched) / len(job_skills)) * 100

    return round(match_percent, 2), matched, missing