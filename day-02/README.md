# Day 2: Data with pandas

What I built: Loaded students.csv with pandas and ran an exploratory summary script in day-02/explore.py.

What it printed:Dataset shape, top 5 rows, missing value counts, overall average score, pass count, and branch-wise counts/averages.

What I learned:How to inspect DataFrames with read_csv, head, shape, isna().sum(), value_counts, and groupby, and what surprised me in the branch/score numbers.

![output](output_day2.png)

> How: open Day 2 in your ByteClass classroom and do its 5 steps, all in the browser. Fill the 3 lines above. Upload your screenshot as output_day2.png (that exact name) so the picture line shows it.

---
<details><summary>Only if you use a laptop with Git (not needed in the browser)</summary>

## Learn
- A table in Python is a DataFrame
- read_csv, head, shape, value_counts, groupby
- Always check missing values with isna().sum()

## Steps
1. Open your repo folder. Laptop: open Git Bash (Windows) or Terminal (Mac / Linux) and run `cd cbc-internship-ai` then `git pull`. Colab: in a cell run `!git clone https://github.com/<your-username>/cbc-internship-ai.git` (first time only), then `%cd cbc-internship-ai` and `!git pull`; in Colab put `!` before every command below.
2. Make the folder: `mkdir -p day-02` (it is fine if it is already there).
3. Make the file `day-02/explore.py`: in VS Code press File > New File, paste the whole Script above, press Ctrl + S (Mac: Cmd + S) and save it as `day-02/explore.py`. Colab: start a new cell with the line `%%writefile day-02/explore.py`, paste the script under it and run the cell.
4. Look at data/students.csv (200 students: branch, study hours, attendance, score, passed).
5. Run it from the repo folder: `python day-02/explore.py`. Colab: `!python day-02/explore.py`.
6. Read what it prints. No red error? Good. Take a screenshot of the output (Windows: Win + Shift + S, Mac: Cmd + Shift + 4) and save it as `output_day2.png`.
7. Write 3 lines in day-02/README.md: what surprised you in the numbers.
8. Finish `day-02/README.md`: 3 short lines (what you built, what it printed, one thing you learned) plus your answers to the steps above. Save the screenshot in the same folder as `output_day2.png` and add the line `![output](output_day2.png)`.
9. Save it on GitHub: `git add .` then `git commit -m "Day 2: Data with pandas"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
10. Open https://github.com/<your-username>/cbc-internship-ai/tree/main/day-02 and check your files are there. Copy that address, paste it in the Day 2 box below and press Send. Day 3 opens at once.
11. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-ai` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
Load data/students.csv. Print rows and columns, the first 5 rows, missing values, the average score, how many passed, students per branch and the average score per branch.

## Run
```
python day-02/explore.py
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>
