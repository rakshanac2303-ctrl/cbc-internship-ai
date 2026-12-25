# day-13/test_app_ui.py  - run:  python day-13/test_app_ui.py
# Opens the Streamlit app without a browser, types a question and checks the answer.
import os, sys
APP = os.path.abspath("project/app.py")
sys.path.insert(0, os.path.dirname(APP))
from streamlit.testing.v1 import AppTest

at = AppTest.from_file(APP).run()
print("Title:", at.title[0].value)
at.text_input[0].input("how do I pay the fee?").run()
print("Answer box:", at.success[0].value)
print("Source line:", at.markdown[-1].value if at.markdown else "")
at.text_input[0].input("who won the cricket match?").run()
print("Unknown question:", at.warning[0].value)
