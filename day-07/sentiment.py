# day-07/sentiment.py  - run in Google Colab (first run downloads a free model, about 260 MB)
#   pip install transformers torch      (Colab already has both)
import csv
from transformers import pipeline

sent = pipeline("sentiment-analysis", model="distilbert/distilbert-base-uncased-finetuned-sst-2-english")

reviews = [
    "The dosa was crispy and hot, loved it!",
    "Too crowded at lunch, waited 20 minutes.",
    "Fresh juice and friendly staff.",
    "The sambar was cold and too salty.",
    "Good food for the price.",
]
results = sent(reviews)
with open("day-07/results.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["review", "label", "score"])
    for text, r in zip(reviews, results):
        w.writerow([text, r["label"], round(r["score"], 3)])
        print(f"{r['label']:8} {r['score']:.3f}  {text}")
print("Saved day-07/results.csv")
