"""Small unweighted survey examples. Run with Python 3.9 or later."""
from itertools import combinations


def nps(scores):
    """Net Promoter Score in points. Reject missing or invalid ratings."""
    scores = list(scores)
    if not scores or any(type(x) is not int or not 0 <= x <= 10 for x in scores):
        raise ValueError("Expected one or more integer ratings from 0 to 10")
    return 100 * sum((x >= 9) - (x <= 6) for x in scores) / len(scores)


def best_reach(choices, k):
    """Return every best bundle and the number of people reached."""
    if not choices or type(k) is not int or not 1 <= k <= len(choices):
        raise ValueError("Choose between one and all available products")
    audiences = {item: set(ids) for item, ids in choices.items()}
    best, winners = -1, []
    for bundle in combinations(audiences, k):
        reached = len(set().union(*(audiences[item] for item in bundle)))
        if reached > best:
            best, winners = reached, []
        if reached == best:
            winners.append(bundle)
    return winners, best


if __name__ == "__main__":
    # Eight fictional respondents. Each set contains the interested IDs.
    choices = {
        "Mango": {1, 2, 3, 4, 5},
        "Peach": {1, 2, 3, 4},
        "Yuzu": {6, 7, 8},
    }
    print("NPS:", nps([10, 9, 8, 7, 6, 10, 5, 9]))
    print("Best pair and reach:", best_reach(choices, 2))
