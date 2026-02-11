def calculate_match(candidate_skills, job_skills):
    if not candidate_skills:
        return 0.0
    
    # Convert everything to lowercase and remove extra spaces
    c_set = set(s.strip().lower() for s in candidate_skills.split(',') if s.strip())
    j_set = set(s.strip().lower() for s in job_skills.split(',') if s.strip())
    
    if not j_set:
        return 0.0
        
    # Find common skills between candidate and job
    common = c_set.intersection(j_set)
    score = (len(common) / len(j_set)) * 100
    return round(score, 2)