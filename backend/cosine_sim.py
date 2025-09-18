# cosine_sim.py
"""
Cosine similarity using TF-IDF (sklearn).
Returns percent similarity (0.00 - 100.00)
"""
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def cosine_similarity_percent(text1, text2):
    try:
        # small preprocessing implicitly handled by TfidfVectorizer
        vect = TfidfVectorizer().fit_transform([text1 or "", text2 or ""])
        sim = cosine_similarity(vect[0:1], vect[1:2])[0][0]
        return round(float(sim) * 100, 2)
    except Exception as e:
        # print optionally for debugging
        print("cosine_similarity_percent error:", e)
        return 0.0
