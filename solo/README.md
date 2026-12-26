# Build it yourself: Count per city

The lending team asks you for one function. Nobody gives you the code: you write it, and GitHub checks it for you.

## The task

For every city, count the loan applications whose score is at least t. Return a list of [city, count] pairs, only for a city that has at least one. Biggest count first; when two counts are equal, the city that comes first from A to Z goes first.

## Your function

Write `count_at_least(rows, t)` in `solo/solve.py`. Each row is a dict with `id`, `cat` (the city) and `num` (the score). `load_rows()` in `solo/rows.py` reads your own data file `solo/data.csv` (48 loan applications).

## Rules

- An empty list gives `[]`.
- t that is not a whole number, or smaller than 0: raise ValueError.
- Never change the list you get (sort a copy).
- Only the standard library. No AI-written code: you explain your code to your trainer / mentor in a review call.

## A small example (the first 8 rows, t = 552)

| id | city | score |
|---|---|---|
| 129 | indore | 708 |
| 131 | indore | 518 |
| 133 | kochi | 878 |
| 134 | kochi | 454 |
| 136 | indore | 521 |
| 138 | pune | 382 |
| 141 | kochi | 838 |
| 142 | chennai | 587 |

Answer: `[["kochi",2],["chennai",1],["indore",1]]`

## The 6 checks

1-3. Your answer for 3 cases made for you (t = 552, 444, 606 on the first half)
4. An empty list gives []
5. A bad t is refused
6. The rows you got are unchanged

Push to main: the Actions tab runs `solo` and shows Check 1 to Check 6. When all 6 are green, press **Check my 6 checks** in your classroom.

Do not change `solo/test_solo.py`, `solo/rows.py`, `solo/data.csv` or `.github/workflows/solo.yml`: the Check button compares them.
