# Day 9: Embeddings and meaning search

What I built: ...Built a meaning-based FAQ search system using Python, TF-IDF vectorization, and cosine similarity to find relevant answers from college FAQs.

What it printed: ...Displayed the number of numerical values in each FAQ vector and showed the best matching FAQ questions and answers for fee payment, exam dates, and portal password queries.

What I learned: ...Learned how embeddings convert text into numerical representations, how TF-IDF works, and how cosine similarity helps identify questions with similar meanings.

![output](output_day9.png)

> How: open Day 9 in your ByteClass classroom and do its 5 steps, all in the browser. Fill the 3 lines above. Upload your screenshot as output_day9.png (that exact name) so the picture line shows it.

---
<details><summary>Only if you use a laptop with Git (not needed in the browser)</summary>

## Learn
- An embedding is a list of numbers for a piece of text
- Cosine similarity: 1.0 = same direction (same meaning), 0 = unrelated
- Word pieces let 'fee' match 'fees' and 'exam' match 'exams'

## Steps
1. Open your repo folder. Laptop: open Git Bash (Windows) or Terminal (Mac / Linux) and run `cd cbc-internship-ai` then `git pull`. Colab: in a cell run `!git clone https://github.com/<your-username>/cbc-internship-ai.git` (first time only), then `%cd cbc-internship-ai` and `!git pull`; in Colab put `!` before every command below.
2. Make the folder: `mkdir -p day-09` (it is fine if it is already there).
3. Make the file `day-09/meaning_search.py`: in VS Code press File > New File, paste the whole Script above, press Ctrl + S (Mac: Cmd + S) and save it as `day-09/meaning_search.py`. Colab: start a new cell with the line `%%writefile day-09/meaning_search.py`, paste the script under it and run the cell.
4. Run it from the repo folder: `python day-09/meaning_search.py`. Colab: `!python day-09/meaning_search.py`.
5. Read what it prints. No red error? Good. Take a screenshot of the output (Windows: Win + Shift + S, Mac: Cmd + Shift + 4) and save it as `output_day9.png`.
6. Try 3 questions of your own in the list and note the best match and score.
7. Bonus in Colab: try the sentence-transformers lines at the bottom and compare.
8. Finish `day-09/README.md`: 3 short lines (what you built, what it printed, one thing you learned) plus your answers to the steps above. Save the screenshot in the same folder as `output_day9.png` and add the line `![output](output_day9.png)`.
9. Save it on GitHub: `git add .` then `git commit -m "Day 9: Embeddings and meaning search"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
10. Open https://github.com/<your-username>/cbc-internship-ai/tree/main/day-09 and check your files are there. Copy that address, paste it in the Day 9 box below and press Send. Day 10 opens at once.
11. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-ai` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
Turn the 20 FAQ questions in data/faq.csv into vectors and find the closest FAQ for 3 questions written in different words.

## Run
```
python day-09/meaning_search.py
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>
