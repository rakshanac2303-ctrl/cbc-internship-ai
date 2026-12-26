"""Build it yourself: Count per city. Write your own code here (read solo/README.md)."""



def count_at_least(rows, t):
    if type(t) is not int or t < 0:
        raise ValueError("t must be a non-negative integer")

    counts = {}

    for row in rows:
        if row["num"] >= t:
            city = row["cat"]
            counts[city] = counts.get(city, 0) + 1

    result = sorted(
        counts.items(),
        key=lambda item: (-item[1], item[0])
    )

    return [[city, count] for city, count in result]
