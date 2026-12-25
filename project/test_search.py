# project/test_search.py  (Day 14) - run:  python project/test_search.py
from search import search

MIN_SCORE = 0.30
TESTS = [
    ("How do I pay the fee?", "UPI"),
    ("When is the semester exam?", "15 December"),
    ("Where is the library?", "2nd floor"),
    ("Can I get Wi-Fi?", "Wi-Fi"),
    ("Who won the cricket match?", None),        # must say I do not know
]
passed = 0
for q, must in TESTS:
    ans, src, score = search(q, k=1)[0]
    got = ans if score >= MIN_SCORE else "I do not know"
    ok = (must is None and got == "I do not know") or (must is not None and must in got)
    passed += ok
    print(f"{'PASS' if ok else 'FAIL'}  {q}  ->  {got[:60]} ({score:.2f})")
print(f"\n{passed} of {len(TESTS)} tests passed")
