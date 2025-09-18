# rabin_karp.py
"""
Simple shingle-based Rabin-Karp style similarity:
- Build k-word shingles from each text
- Compute common shingles and a similarity % (F1-like)
Returns: (similarity_percent, list_of_common_shingles)
"""
def get_ngrams(words, k):
    if not words or len(words) < k:
        return []
    return [' '.join(words[i:i+k]) for i in range(len(words)-k+1)]

def rabin_karp_similarity(text1, text2, k=5):
    """
    text1, text2: cleaned strings (space-separated)
    k: shingle size (words)
    """
    w1 = text1.split()
    w2 = text2.split()
    shingles1 = get_ngrams(w1, k)
    shingles2 = get_ngrams(w2, k)
    set1 = set(shingles1)
    set2 = set(shingles2)

    if not set1 and not set2:
        return 0.0, []

    common = list(set1.intersection(set2))
    # similarity: 2*|common| / (|set1| + |set2|) *100  (harmonic / F1-like)
    denom = (len(set1) + len(set2))
    sim = (2 * len(common) / denom) * 100 if denom > 0 else 0.0
    return round(sim, 2), common
