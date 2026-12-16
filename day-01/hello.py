# day-01/hello.py  - run from the repo folder:  python day-01/hello.py
import platform
from datetime import date

name = "RAKSHANA C"          # change to your name
goal = "Al-Powered Smart Food Waste Reduction and Sustainable Redistribution Ecosystem for Institutional Kitchens and Food Processing Units"   # change to your goal

print(f"Hi, I am {name}. Today is {date.today():%d %b %Y}.")
print(f"My goal for this internship: {goal}.")
print("Python version:", platform.python_version())
