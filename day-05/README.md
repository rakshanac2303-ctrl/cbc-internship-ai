# Day 5: Save, load and explain your model

What I built: Created day-05/save_and_predict.py in the cbc-internship-ai repo to train a DecisionTreeClassifier on the Iris dataset, save the model to day-05/model.joblib using joblib.dump, reload it with joblib.load to predict the species of three new flower samples, and print the ranked feature_importances_.

What it printed:Confirmation that day-05/model.joblib was saved, the predicted Iris species for each of the three sample flower measurements, and the four features sorted from highest to lowest importance. 

What I learned: Model persistence: Using joblib to save and load trained models allows inference programs to make predictions without retraining from scratch.

Interpretability: feature_importances_ shows which input measurements contributed most to the decision tree's splits.

Good practice: Always evaluate a model on a separate test split before saving it for real use, and only load .joblib files from trusted sources.

![output](output_day5.png)

> How: open Day 5 in your ByteClass classroom and do its 5 steps, all in the browser. Fill the 3 lines above. Upload your screenshot as output_day5.png (that exact name) so the picture line shows it.

---
<details><summary>Only if you use a laptop with Git (not needed in the browser)</summary>

## Learn
- Save a trained model with joblib so you never train twice
- feature_importances_ tells you which input mattered most
- Write a README a recruiter understands in 30 seconds

## Steps
1. Open your repo folder. Laptop: open Git Bash (Windows) or Terminal (Mac / Linux) and run `cd cbc-internship-ai` then `git pull`. Colab: in a cell run `!git clone https://github.com/<your-username>/cbc-internship-ai.git` (first time only), then `%cd cbc-internship-ai` and `!git pull`; in Colab put `!` before every command below.
2. Make the folder: `mkdir -p day-05` (it is fine if it is already there).
3. Make the file `day-05/save_and_predict.py`: in VS Code press File > New File, paste the whole Script above, press Ctrl + S (Mac: Cmd + S) and save it as `day-05/save_and_predict.py`. Colab: start a new cell with the line `%%writefile day-05/save_and_predict.py`, paste the script under it and run the cell.
4. Run it from the repo folder: `python day-05/save_and_predict.py`. Colab: `!python day-05/save_and_predict.py`.
5. Read what it prints. No red error? Good. Take a screenshot of the output (Windows: Win + Shift + S, Mac: Cmd + Shift + 4) and save it as `output_day5.png`.
6. Check that day-05/model.joblib was created.
7. Add a screenshot of the output and 3 lines on 'which measurement matters most' to README.
8. Add *.joblib to .gitignore if the file is big.
9. Finish `day-05/README.md`: 3 short lines (what you built, what it printed, one thing you learned) plus your answers to the steps above. Save the screenshot in the same folder as `output_day5.png` and add the line `![output](output_day5.png)`.
10. Save it on GitHub: `git add .` then `git commit -m "Day 5: Save, load and explain your model"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
11. Open https://github.com/<your-username>/cbc-internship-ai/tree/main/day-05 and check your files are there. Copy that address, paste it in the Day 5 box below and press Send. Day 6 opens at once.
12. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-ai` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
Train on all Iris data, save the model to day-05/model.joblib, load it again and predict 3 flowers. Print which measurement matters most.

## Run
```
python day-05/save_and_predict.py
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>
