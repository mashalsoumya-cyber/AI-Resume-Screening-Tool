from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

SKILLS = [
    "python", "pandas", "numpy", "sql", "excel", "machine learning",
    "scikit-learn", "data analysis", "visualization", "power bi",
    "tableau", "github", "html", "css", "javascript", "fastapi",
    "streamlit", "flask", "django", "nlp", "deep learning"
]

def extract_skills(text):
    matched = []
    for skill in SKILLS:
        if skill in text:
            matched.append(skill)
    return matched

def calculate_similarity(job_description, resume_text):
    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform([job_description, resume_text])
    score = cosine_similarity(vectors[0:1], vectors[1:2])[0][0]
    return round(score * 100, 2)

def get_decision(score):
    if score >= 18:
        return "Shortlisted"
    elif score >= 10:
        return "Review Manually"
    else:
        return "Rejected"