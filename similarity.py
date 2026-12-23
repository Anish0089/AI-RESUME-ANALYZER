from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import spacy


_nlp = spacy.load("en_core_web_sm")


def tfidf_similarity(resume_text, job_description):
    
    if not job_description.strip():
        return None

    documents = [resume_text, job_description.lower()]

    vectorizer = TfidfVectorizer(stop_words="english")
    tfidf_matrix = vectorizer.fit_transform(documents)


    similarity_score = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]

    return round(similarity_score * 100, 1)


def spacy_similarity(resume_text, job_description):
    
    if not job_description.strip():
        return None

    doc1 = _nlp(resume_text)
    doc2 = _nlp(job_description.lower())

    similarity_score = doc1.similarity(doc2)
    return round(similarity_score * 100, 1)