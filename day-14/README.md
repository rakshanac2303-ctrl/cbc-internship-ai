# Day 14: Test, README and demo video

What I built: ...Created a test script to check whether the Campus FAQ search engine returns correct answers for different college-related questions.

What it printed: ...Displayed PASS or FAIL for five test cases, including fee payment, semester exams, library location, Wi-Fi, and an unknown question.

What I learned: ...Learned how to write automated tests, validate search results, check similarity scores, and handle questions that are not available in the FAQ database.

![output](output_day14.png)

> How: open Day 14 in your ByteClass classroom and do its 5 steps, all in the browser. Fill the 3 lines above. Upload your screenshot as output_day14.png (that exact name) so the picture line shows it.

---
<details><summary>Only if you use a laptop with Git (not needed in the browser)</summary>

## Learn
- Your 5 test questions become real tests
- README: what, why, how to run, screenshots
- Record a 2-minute screen video of the app

## Steps
1. Open your repo folder. Laptop: open Git Bash (Windows) or Terminal (Mac / Linux) and run `cd cbc-internship-ai` then `git pull`. Colab: in a cell run `!git clone https://github.com/<your-username>/cbc-internship-ai.git` (first time only), then `%cd cbc-internship-ai` and `!git pull`; in Colab put `!` before every command below.
2. Make the folder: `mkdir -p project` (it is fine if it is already there).
3. Make the file `project/test_search.py`: in VS Code press File > New File, paste the part of the Script above from the line `# ===== project/test_search.py =====` down to the next `# =====` line, press Ctrl + S (Mac: Cmd + S) and save it as `project/test_search.py`. Colab: start a new cell with the line `%%writefile project/test_search.py`, paste the script under it and run the cell.
4. Make the file `project/requirements.txt`: in VS Code press File > New File, paste the part of the Script above from the line `# ===== project/requirements.txt =====` down to the next `# =====` line, press Ctrl + S (Mac: Cmd + S) and save it as `project/requirements.txt`. Colab: start a new cell with the line `%%writefile project/requirements.txt`, paste the script under it and run the cell.
5. Run it from the repo folder: `cd project && python test_search.py`, then `cd ..` to go back to the repo folder. Colab: `!cd project && python test_search.py`.
6. Read what it prints. No red error? Good. Take a screenshot of the output (Windows: Win + Shift + S, Mac: Cmd + Shift + 4) and save it as `output_day14.png`.
7. Finish README (run command + screenshots) and record a 2-minute video.
8. Finish `project/README.md`: 3 short lines (what you built, what it printed, one thing you learned) plus your answers to the steps above. Save the screenshot in the same folder as `output_day14.png` and add the line `![output](output_day14.png)`.
9. Save it on GitHub: `git add .` then `git commit -m "Day 14: Test, README and demo video"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
10. Open https://github.com/<your-username>/cbc-internship-ai/tree/main/project and check your files are there. Copy that address, paste it in the Day 14 box below and press Send. Day 15 opens at once.
11. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-ai` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
Add project/test_search.py with your 5 test questions, project/requirements.txt, a finished README and a demo video link.

## Run
```
cd project && python test_search.py
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>
