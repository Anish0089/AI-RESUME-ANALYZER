
SKILL_KEYWORDS = {
    "Programming Languages": [
        "python", "java", "c++", "javascript", "sql", "r", "c#"
    ],
    "Data Science / AI": [
        "machine learning", "deep learning", "nlp", "pandas", "numpy",
        "tensorflow", "pytorch", "scikit-learn", "data analysis", "ai"
    ],
    "Web Development": [
        "html", "css", "react", "node.js", "django", "flask", "api"
    ],
    "Tools & Platforms": [
        "git", "github", "docker", "aws", "azure", "linux", "excel"
    ],
    "Soft Skills": [
        "communication", "teamwork", "leadership", "problem solving",
        "time management", "adaptability"
    ],
}

def get_all_keywords():
    
    all_keywords = []
    for category_list in SKILL_KEYWORDS.values():
        all_keywords.extend(category_list)
    return all_keywords