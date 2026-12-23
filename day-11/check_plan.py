# day-11/check_plan.py  - run:  python day-11/check_plan.py
# Writes a PLAN.md starter (if you have none) and checks it has every part.
import pathlib

plan = pathlib.Path("project/PLAN.md")
plan.parent.mkdir(exist_ok=True)
if not plan.exists():
    plan.write_text("""# PLAN: Campus FAQ chatbot
## Problem
Students ask the office the same 20 questions every week.
## Users
First-year students, on phone or laptop.
## Data
data/faq.csv (question, answer), 20 rows.
## Flow
question -> search faq -> best answer + score -> show answer and source -> "I do not know" if score is low
## Tests
1. How do I pay the fee? -> fee answer
2. When is the semester exam? -> exam answer
3. Where is the library? -> library answer
4. Can I get Wi-Fi? -> Wi-Fi answer
5. Who won the cricket match? -> I do not know
""")
need = ["## Problem", "## Users", "## Data", "## Flow", "## Tests"]
text = plan.read_text()
for part in need:
    print(("OK      " if part in text else "MISSING ") + part)
tests = [l for l in text.splitlines() if l[:2].strip(". ").isdigit()]
print("Test questions:", len(tests))
