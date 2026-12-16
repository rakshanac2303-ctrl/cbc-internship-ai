# Day 1: Set up Python, Colab and GitHub

What I built: Created a simple Python program using Google Colab.

What it printed: Hi, I am RAKSHANA C. Today is 16 Dec 2026.
My goal for this internship: Al-Powered Smart Food Waste Reduction and Sustainable Redistribution Ecosystem for Institutional Kitchens and Food Processing Units.

What I learned: Learned how to write and run Python code in Google Colab and upload files to GitHub.

![output](output_day1.png):
Python version: 3.13.18

> How: open Day 1 in your ByteClass classroom and do its 5 steps, all in the browser. Fill the 3 lines above. Upload your screenshot as output_day1.png (that exact name) so the picture line shows it.

---
<details><summary>Only if you use a laptop with Git (not needed in the browser)</summary>

## Learn
- What AI, ML and GenAI mean in one line each
- Python runs your code line by line; print shows a result
- GitHub keeps every version of your work and is your public portfolio

## Steps
1. Open your repo folder. Laptop: open Git Bash (Windows) or Terminal (Mac / Linux) and run `cd cbc-internship-ai` then `git pull`. Colab: in a cell run `!git clone https://github.com/<your-username>/cbc-internship-ai.git` (first time only), then `%cd cbc-internship-ai` and `!git pull`; in Colab put `!` before every command below.
2. Not done Day 0 yet? Do it first (open Day 0 above): your repo `cbc-internship-ai` must be on GitHub before you start.
3. Make the folder: `mkdir -p day-01` (it is fine if it is already there).
4. Make the file `day-01/hello.py`: in VS Code press File > New File, paste the whole Script above, press Ctrl + S (Mac: Cmd + S) and save it as `day-01/hello.py`. Colab: start a new cell with the line `%%writefile day-01/hello.py`, paste the script under it and run the cell.
5. Change name and goal to yours.
6. Run it from the repo folder: `python day-01/hello.py`. Colab: `!python day-01/hello.py`.
7. Read what it prints. No red error? Good. Take a screenshot of the output (Windows: Win + Shift + S, Mac: Cmd + Shift + 4) and save it as `output_day1.png`.
8. Finish `day-01/README.md`: 3 short lines (what you built, what it printed, one thing you learned). Save the screenshot in the same folder as `output_day1.png` and add the line `![output](output_day1.png)`.
9. Save it on GitHub: `git add .` then `git commit -m "Day 1: Set up Python, Colab and GitHub"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
10. Open https://github.com/<your-username>/cbc-internship-ai/tree/main/day-01 and check your files are there. Copy that address, paste it in the Day 1 box below and press Send. Day 2 opens at once.
11. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-ai` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
Make your repo from the starter, add your name and goal to README.md, and push day-01/hello.py that prints your name, today's date and your Python version.

## Run
```
python day-01/hello.py
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>
