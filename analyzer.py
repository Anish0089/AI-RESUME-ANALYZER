import re
from skills_data import SKILL_KEYWORDS
from similarity import tfidf_similarity, spacy_similarity

def find_matched_keywords(resume_text, keyword_list):
    
    matched = []
    for keyword in keyword_list:
        pattern = r'\b' + re.escape(keyword.lower()) + r'\b'
        if re.search(pattern, resume_text):
            matched.append(keyword)
    return matched

def analyze_resume(resume_text, job_description=""):
    
    category_results = {}
    total_matched = 0
    total_possible = 0

    for category, keywords in SKILL_KEYWORDS.items():
        matched = find_matched_keywords(resume_text, keywords)
        category_results[category] = {
            "matched": matched,
            "missing": [k for k in keywords if k not in matched],
            "score": round(len(matched) / len(keywords) * 100, 1)
        }
        total_matched += len(matched)
        total_possible += len(keywords)

    overall_score = round(total_matched / total_possible * 100, 1)

    
    tfidf_score = tfidf_similarity(resume_text, job_description)
    spacy_score = spacy_similarity(resume_text, job_description)

    return {
        "overall_score": overall_score,
        "categories": category_results,
        "tfidf_match_score": tfidf_score,
        "spacy_match_score": spacy_score
    }