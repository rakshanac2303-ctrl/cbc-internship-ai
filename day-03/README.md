# Day 3: Your first ML model

What I built: A DecisionTreeClassifier in day-03/first_model.py using scikit-learn's Iris dataset (80/20 train-test split with random_state=42) to evaluate accuracy and predict the species of a sample flower [5.1, 3.5, 1.4, 0.2].

What it printed: Train rows: 120 | Test rows: 30, Accuracy: 100.0 %, and Flower [5.1, 3.5, 1.4, 0.2] is class 0 = setosa.

What I learned: How the basic supervised ML workflow works (train_test_split → fit → predict → accuracy_score), why random_state=42 keeps results reproducible, and that 100% accuracy on a 30-row test split is a good sanity check rather than proof the model generalizes well.

![output](output_day3.png)

> How: open Day 3 in your ByteClass classroom and do its 5 steps, all in the browser. Fill the 3 lines above. Upload your screenshot as output_day3.png (that exact name) so the picture line shows it.

---
<details><summary>Only if you use a laptop with Git (not needed in the browser)</summary>

## Learn
- Train data teaches, test data checks
- A decision tree learns if-then rules from examples
- Accuracy = correct answers / all answers

## Steps
1. Open your repo folder. Laptop: open Git Bash (Windows) or Terminal (Mac / Linux) and run `cd cbc-internship-ai` then `git pull`. Colab: in a cell run `!git clone https://github.com/<your-username>/cbc-internship-ai.git` (first time only), then `%cd cbc-internship-ai` and `!git pull`; in Colab put `!` before every command below.
2. Make the folder: `mkdir -p day-03` (it is fine if it is already there).
3. Make the file `day-03/first_model.py`: in VS Code press File > New File, paste the whole Script above, press Ctrl + S (Mac: Cmd + S) and save it as `day-03/first_model.py`. Colab: start a new cell with the line `%%writefile day-03/first_model.py`, paste the script under it and run the cell.
4. Run it from the repo folder: `python day-03/first_model.py`. Colab: `!python day-03/first_model.py`.
5. Read what it prints. No red error? Good. Take a screenshot of the output (Windows: Win + Shift + S, Mac: Cmd + Shift + 4) and save it as `output_day3.png`.
6. After it runs, note the accuracy and the predicted flower.
7. Change random_state to 7 and run again: does accuracy change? Write why in README.
8. Finish `day-03/README.md`: 3 short lines (what you built, what it printed, one thing you learned) plus your answers to the steps above. Save the screenshot in the same folder as `output_day3.png` and add the line `![output](output_day3.png)`.
9. Save it on GitHub: `git add .` then `git commit -m "Day 3: Your first ML model"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
10. Open https://github.com/<your-username>/cbc-internship-ai/tree/main/day-03 and check your files are there. Copy that address, paste it in the Day 3 box below and press Send. Day 4 opens at once.
11. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-ai` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
Train a DecisionTreeClassifier on the Iris flowers data (80 % train, 20 % test, random_state 42). Print the accuracy and predict the flower [5.1, 3.5, 1.4, 0.2].

## Run
```
python day-03/first_model.py
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>
