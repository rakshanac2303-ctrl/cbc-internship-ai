# Day 13: Add a web page with Streamlit

What I built: ...Created a Campus FAQ Bot web application using Streamlit. It allows students to ask college-related questions and displays answers from the FAQ database with their sources.

What it printed: ...The app displayed the Campus FAQ Bot title, answers to fee payment questions, source details, and an unknown-answer warning for unrelated questions.

What I learned: ...Learned how to build a simple interactive web application using Streamlit, connect it with a search function, display answers, and test the app UI using Streamlit AppTest.

![output](output_day13.png)

> How: open Day 13 in your ByteClass classroom and do its 5 steps, all in the browser. Fill the 3 lines above. Upload your screenshot as output_day13.png (that exact name) so the picture line shows it.

---
<details><summary>Only if you use a laptop with Git (not needed in the browser)</summary>

## Learn
- st.title, st.text_input, st.success, st.warning
- Run locally with streamlit run
- Show the source under every answer

## Steps
1. Open your repo folder. Laptop: open Git Bash (Windows) or Terminal (Mac / Linux) and run `cd cbc-internship-ai` then `git pull`. Colab: in a cell run `!git clone https://github.com/<your-username>/cbc-internship-ai.git` (first time only), then `%cd cbc-internship-ai` and `!git pull`; in Colab put `!` before every command below.
2. Make the folder: `mkdir -p project day-13` (it is fine if it is already there).
3. Make the file `project/app.py`: in VS Code press File > New File, paste the part of the Script above from the line `# ===== project/app.py =====` down to the next `# =====` line, press Ctrl + S (Mac: Cmd + S) and save it as `project/app.py`. Colab: start a new cell with the line `%%writefile project/app.py`, paste the script under it and run the cell.
4. Make the file `day-13/test_app_ui.py`: in VS Code press File > New File, paste the part of the Script above from the line `# ===== day-13/test_app_ui.py =====` down to the next `# =====` line, press Ctrl + S (Mac: Cmd + S) and save it as `day-13/test_app_ui.py`. Colab: start a new cell with the line `%%writefile day-13/test_app_ui.py`, paste the script under it and run the cell.
5. `pip install streamlit`
6. Run it from the repo folder: `python day-13/test_app_ui.py`. To see it in the browser run `streamlit run project/app.py` and open the address it prints (http://localhost:8501), stop it with Ctrl + C. Colab: `!python day-13/test_app_ui.py`.
7. Read what it prints. No red error? Good. Take a screenshot of the output (Windows: Win + Shift + S, Mac: Cmd + Shift + 4) and save it as `output_day13.png`.
8. Ask 3 questions in the browser at http://localhost:8501 and take screenshots.
9. Run `python day-13/test_app_ui.py` to test it without a browser.
10. Finish `project/README.md`: 3 short lines (what you built, what it printed, one thing you learned) plus your answers to the steps above. Save the screenshot in the same folder as `output_day13.png` and add the line `![output](output_day13.png)`.
11. Save it on GitHub: `git add .` then `git commit -m "Day 13: Add a web page with Streamlit"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
12. Open https://github.com/<your-username>/cbc-internship-ai/tree/main/project and check your files are there. Copy that address, paste it in the Day 13 box below and press Send. Day 14 opens at once.
13. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-ai` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
Build project/app.py: a question box, the best answer with its source and score, other close answers, and "I do not know" for unknown questions.

## Run
```
python day-13/test_app_ui.py   (or: streamlit run project/app.py)
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>
