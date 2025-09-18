# mcdm.py
"""
Simple weighted-normalization scoring for the three algorithms.
- similarities: list of percents (higher better)
- times: list of seconds (lower better)
- memories: list of bytes (lower better)

Returns dict with keys 'rabin_karp', 'ngram', 'cosine'
Score is normalized between 0..1 (rounded to 4 decimals)
"""

def normalize_list(vals):
    # avoid division by zero if all equal
    mn = min(vals)
    mx = max(vals)
    if mx == mn:
        return [1.0 for _ in vals]
    return [(v - mn) / (mx - mn) for v in vals]

def compute_scores(similarities, times, memories, weights=None):
    if weights is None:
        # default importance: accuracy > time > memory
        weights = {'acc': 0.6, 'time': 0.25, 'mem': 0.15}

    # normalize (0..1) where higher is better
    acc_norm = normalize_list(similarities)          # higher better
    time_norm_raw = normalize_list(times)            # higher means slower -> invert
    mem_norm_raw = normalize_list(memories)          # higher means more memory -> invert

    time_norm = [1 - v for v in time_norm_raw]
    mem_norm = [1 - v for v in mem_norm_raw]

    scores = []
    for a, t, m in zip(acc_norm, time_norm, mem_norm):
        sc = a * weights['acc'] + t * weights['time'] + m * weights['mem']
        scores.append(round(sc, 4))

    return {
        'rabin_karp': scores[0],
        'ngram': scores[1],
        'cosine': scores[2]
    }
