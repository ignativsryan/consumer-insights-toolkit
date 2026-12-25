# Consumer insights toolkit

**Which two flavours should make the cut?** Mango gets five votes, peach gets four and yuzu gets three. Pick the two favourites and you reach only five people. Pick mango and yuzu and you reach all eight.

The difference is overlap. Everyone who picked peach also picked mango.

## Try it locally

Run [insights.py](insights.py) with Python 3.9 or later. It uses only the standard library and eight fictional respondents.

```sh
python3 insights.py
```

### 1 · Unduplicated reach

Each number represents one respondent. A person can select multiple flavours.

| Pair | People reached | Reach |
| --- | --- | ---: |
| Mango + Yuzu | 1, 2, 3, 4, 5, 6, 7, 8 | 8/8 · 100% |
| Peach + Yuzu | 1, 2, 3, 4, 6, 7, 8 | 7/8 · 87.5% |
| Mango + Peach | 1, 2, 3, 4, 5 | 5/8 · 62.5% |

`best_reach(choices, k)` evaluates every combination of k options and returns all ties for the highest unique count. Include people who chose nothing in the survey base when calculating percentages. This example covers the reach component of TURF. It does not estimate purchase frequency or sales.

### 2 · Net Promoter Score

For a separate recommendation question, the eight ratings are **10, 9, 8, 7, 6, 10, 5, 9**.

| Group | Score | Count |
| --- | --- | ---: |
| Promoters | 9–10 | 4 |
| Passives | 7–8 | 2 |
| Detractors | 0–6 | 2 |

`nps(scores)` returns **+25 points**. Four promoters minus two detractors, divided by eight valid responses and multiplied by 100. Passives stay in the denominator. The function rejects empty input and any value outside the integer scale.

## Scope

Both examples are unweighted. The reach search is exhaustive, so start with a small set of options. Use synthetic IDs when sharing examples. No client or participant data is included.
