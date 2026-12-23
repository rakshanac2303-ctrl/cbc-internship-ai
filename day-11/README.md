# Day 11: Plan the project

What I built: ...Created a project planning checker using Python that generates a PLAN.md starter file for a Campus FAQ chatbot and verifies all the important sections.

What it printed: ...Displayed OK status for all five sections: Problem, Users, Data, Flow, and Tests. It also printed the total number of test questions.

What I learned: ...Learned how to plan an AI project, identify user problems, organize data, design workflows, and prepare test cases before development

![output](output_day11.png)

> How: open Day 11 in your ByteClass classroom and do its 5 steps, all in the browser. Fill the 3 lines above. Upload your screenshot as output_day11.png (that exact name) so the picture line shows it.

---
<details><summary>Only if you use a laptop with Git (not needed in the browser)</summary>

## Learn
- Problem, users, data, success test
- Draw the flow in 5 boxes
- Write the test questions BEFORE you build

## Steps
1. Open your repo folder. Laptop: open Git Bash (Windows) or Terminal (Mac / Linux) and run `cd cbc-internship-ai` then `git pull`. Colab: in a cell run `!git clone https://github.com/<your-username>/cbc-internship-ai.git` (first time only), then `%cd cbc-internship-ai` and `!git pull`; in Colab put `!` before every command below.
2. Make the folder: `mkdir -p day-11` (it is fine if it is already there).
3. Make the file `day-11/check_plan.py`: in VS Code press File > New File, paste the whole Script above, press Ctrl + S (Mac: Cmd + S) and save it as `day-11/check_plan.py`. Colab: start a new cell with the line `%%writefile day-11/check_plan.py`, paste the script under it and run the cell.
4. Run it from the repo folder: `python day-11/check_plan.py`. Colab: `!python day-11/check_plan.py`.
5. Read what it prints. No red error? Good. Take a screenshot of the output (Windows: Win + Shift + S, Mac: Cmd + Shift + 4) and save it as `output_day11.png`.
6. When you run it, it creates project/PLAN.md if you have none.
7. Edit project/PLAN.md in your own words (your college, your users).
8. Open 5 GitHub issues: data, search, answer, web page, tests.
9. Run the checker again until every part says OK.
10. Finish `day-11/README.md`: 3 short lines (what you built, what it printed, one thing you learned) plus your answers to the steps above. Save the screenshot in the same folder as `output_day11.png` and add the line `![output](output_day11.png)`.
11. Save it on GitHub: `git add .` then `git commit -m "Day 11: Plan the project"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
12. Open https://github.com/<your-username>/cbc-internship-ai/tree/main/day-11 and check your files are there. Copy that address, paste it in the Day 11 box below and press Send. Day 12 opens at once.
13. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-ai` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
Write project/PLAN.md with Problem, Users, Data, Flow and 5 test questions, and open 5 GitHub issues for the work.

## Run
```
python day-11/check_plan.py
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>
