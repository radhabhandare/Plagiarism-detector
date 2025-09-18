# ngram.py
"""
N-gram based Jaccard similarity over word n-grams.
If return_matches=True, returns (jaccard_percent, list_of_common_ngrams)
Else returns jaccard_percent
"""
def make_ngrams(words, n):
    if not words or len(words) < n:
        return []
    return [' '.join(words[i:i+n]) for i in range(len(words)-n+1)]

def ngram_jaccard_similarity(text1, text2, n=3, return_matches=False):
    w1 = text1.split()
    w2 = text2.split()
    s1 = set(make_ngrams(w1, n))
    s2 = set(make_ngrams(w2, n))

    if not s1 and not s2:
        return (0.0, []) if return_matches else 0.0

    inter = s1.intersection(s2)
    union = s1.union(s2)
    jacc = (len(inter) / len(union)) * 100 if len(union) > 0 else 0.0
    jacc_rounded = round(jacc, 2)

    if return_matches:
        return jacc_rounded, list(inter)
    return jacc_rounded
