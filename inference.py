"""Small-sample comparisons for one signed offset per preparation."""
from collections import Counter
from math import isfinite, sqrt
from statistics import mean, variance


def _sample(values, minimum=2):
    xs = tuple(values)
    if not minimum <= len(xs) <= 26 or not all(isfinite(x) for x in xs):
        raise ValueError("check sample size and finite offsets")
    return xs


def signed_rank(values):
    """Double midranks to keep the exact randomization distribution integral."""
    xs = [x for x in _sample(values, 1) if x]
    if not xs:
        return dict(n=0, positive=0, p=None)
    magnitudes = sorted(abs(x) for x in xs)
    counts = Counter({0: 1})
    observed = 0
    for x in xs:
        rank = 2*magnitudes.index(abs(x)) + magnitudes.count(abs(x)) + 1
        if x > 0:
            observed += rank
        counts += Counter({total+rank: ways for total, ways in counts.items()})
    center = len(xs)*(len(xs)+1)//2
    tail = sum(n for total, n in counts.items()
               if abs(total-center) >= abs(observed-center))
    return dict(n=len(xs), positive=observed/2, p=tail/2**len(xs))



def _interval(estimate, se, df, confidence):
    from scipy.stats import t

    if not 0 < confidence < 1:
        raise ValueError("invalid confidence")
    if not se:
        return dict(estimate=estimate, se=0, df=None, interval=None)
    radius = float(t.isf((1-confidence)/2, df))*se
    return dict(estimate=estimate, se=se, df=df,
                interval=[estimate-radius, estimate+radius])


def paired_mean(values, confidence=0.95):
    """Model independent batch differences as Gaussian."""
    xs = _sample(values)
    return _interval(mean(xs), sqrt(variance(xs)/len(xs)), len(xs)-1, confidence)


def independent(left, right, confidence=0.95):
    """Use disjoint mappings from preparation key to signed offset."""
    if left.keys() & right.keys():
        raise ValueError("shared preparation")
    x, y = _sample(left.values()), _sample(right.values())
    a, b = variance(x)/len(x), variance(y)/len(y)
    df = ((a+b)**2 / (a*a/(len(x)-1) + b*b/(len(y)-1))) if a+b else None
    result = _interval(mean(x)-mean(y), sqrt(a+b), df, confidence)
    result["superiority"] = mean((i > j) + 0.5*(i == j) for i in x for j in y)
    return result


def randomization(left, right):
    """Enumerate fixed-size allocations under exchangeable treatment labels."""
    from itertools import combinations
    from math import comb
    from fractions import Fraction

    if left.keys() & right.keys():
        raise ValueError("shared preparation")
    x, y = _sample(left.values()), _sample(right.values())
    n, k = len(x)+len(y), len(x)
    ways = comb(n, k)
    if ways > 20000:
        raise ValueError("allocation budget exceeded")
    values = tuple(Fraction(v) for v in x+y)
    total = sum(values)

    def distance(group):
        return abs(n*sum(group) - k*total)

    cutoff = distance(values[:k])
    extreme = sum(distance(group) >= cutoff for group in combinations(values, k))
    return dict(allocations=ways, extreme=extreme, p=extreme/ways)
