# Day 8: Prompting basics

What I built: A Python script (day-08/prompts.py) that generates three structured prompts—summarisation, JSON extraction, and age-appropriate explanation—saves them to day-08/prompts.md, and validates a model's JSON reply using Python's json.loads() to check for missing keys and extract skills

What it printed:Saved 3 prompts to day-08/prompts.md
Valid JSON: True | missing keys: none
Skills found: Python, SQL

What I learned: Giving a model a clear role, task, constraints (like word count or sentence limit), and exact output format (like a JSON schema) produces predictable, machine-readable results. Parsing the output with json.loads() catches malformed JSON early, and stripping markdown code fences or handling unexpected types makes the validation safer for real API replies.

![output](output_day8.png)

> How: open Day 8 in your ByteClass classroom and do its 5 steps, all in the browser. Fill the 3 lines above. Upload your screenshot as output_day8.png (that exact name) so the picture line shows it.

---
<details><summary>Only if you use a laptop with Git (not needed in the browser)</summary>

## Learn
- A good prompt has a role, a task, a format and an example
- Zero-shot = no example, few-shot = with examples
- Ask for JSON when a program will read the answer

## Steps
1. Open your repo folder. Laptop: open Git Bash (Windows) or Terminal (Mac / Linux) and run `cd cbc-internship-ai` then `git pull`. Colab: in a cell run `!git clone https://github.com/<your-username>/cbc-internship-ai.git` (first time only), then `%cd cbc-internship-ai` and `!git pull`; in Colab put `!` before every command below.
2. Make the folder: `mkdir -p day-08` (it is fine if it is already there).
3. Make the file `day-08/prompts.py`: in VS Code press File > New File, paste the whole Script above, press Ctrl + S (Mac: Cmd + S) and save it as `day-08/prompts.py`. Colab: start a new cell with the line `%%writefile day-08/prompts.py`, paste the script under it and run the cell.
4. Run it from the repo folder: `python day-08/prompts.py`. Colab: `!python day-08/prompts.py`.
5. Read what it prints. No red error? Good. Take a screenshot of the output (Windows: Win + Shift + S, Mac: Cmd + Shift + 4) and save it as `output_day8.png`.
6. When you run it, it writes day-08/prompts.md.
7. Paste each prompt into a free chat model and paste the reply under it in prompts.md.
8. Paste your JSON reply into the reply line of the script and run it again to check it.
9. Finish `day-08/README.md`: 3 short lines (what you built, what it printed, one thing you learned) plus your answers to the steps above. Save the screenshot in the same folder as `output_day8.png` and add the line `![output](output_day8.png)`.
10. Save it on GitHub: `git add .` then `git commit -m "Day 8: Prompting basics"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
11. Open https://github.com/<your-username>/cbc-internship-ai/tree/main/day-08 and check your files are there. Copy that address, paste it in the Day 8 box below and press Send. Day 9 opens at once.
12. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-ai` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
Write 3 prompts (summarise, extract as JSON, explain like I am 10), save prompts and replies in day-08/prompts.md, and check the JSON reply with Python.

## Run
```
python day-08/prompts.py
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>
