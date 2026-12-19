# Day 7: Ready-made AI with Hugging Face

What I built: Built a Restaurant Review Sentiment Analysis system using Python, NLP, and the DistilBERT model to classify customer reviews as Positive or Negative.

What it printed: Displayed Positive/Negative sentiment labels and confidence scores for five restaurant reviews and saved the results in day-07/results.csv

What I learned: Learned Natural Language Processing (NLP), sentiment analysis, Transformer models, DistilBERT, text classification, and saving results in CSV files.

![output](output_day7.png)

> How: open Day 7 in your ByteClass classroom and do its 5 steps, all in the browser. Fill the 3 lines above. Upload your screenshot as output_day7.png (that exact name) so the picture line shows it.

---
<details><summary>Only if you use a laptop with Git (not needed in the browser)</summary>

## Learn
- A pretrained model already learned from millions of texts
- pipeline() gives you a model in one line
- Free models, no API key; the first run downloads the model

## Steps
1. Open https://colab.research.google.com, sign in with Google and press File > New notebook (Colab already has the big AI libraries).
2. In the first cell run `!mkdir -p day-07` and press Shift + Enter.
3. In a new cell type the line `%%writefile day-07/sentiment.py`, paste the whole Script above under it and press Shift + Enter.
4. In a new cell run `!python day-07/sentiment.py`. The first run downloads a free model (about 260 MB, 1 to 2 minutes).
5. Read what it prints and take a screenshot (Windows: Win + Shift + S, Mac: Cmd + Shift + 4).
6. Replace the 5 reviews with 5 real reviews of your college canteen.
7. Download day-07/results.csv, add it to your repo with a screenshot.
8. Finish `day-07/README.md`: 3 short lines (what you built, what it printed, one thing you learned) plus your answers to the steps above. Save the screenshot in the same folder as `output_day7.png` and add the line `![output](output_day7.png)`.
9. Download your files from Colab (folder icon on the left, right-click > Download). On your laptop put them in `cbc-internship-ai/day-07/`.
10. Save it on GitHub: `git add .` then `git commit -m "Day 7: Ready-made AI with Hugging Face"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
11. Open https://github.com/<your-username>/cbc-internship-ai/tree/main/day-07 and check your files are there. Copy that address, paste it in the Day 7 box below and press Send. Day 8 opens at once.
12. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-ai` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
Run sentiment analysis on 5 reviews of your college canteen with a Hugging Face pipeline and save the results to day-07/results.csv.

## Run
```
python day-07/sentiment.py   (in Colab)
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>
