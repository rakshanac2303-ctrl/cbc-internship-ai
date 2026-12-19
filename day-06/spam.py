# day-06/spam.py  - run:  python day-06/spam.py
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline
from sklearn.metrics import accuracy_score, confusion_matrix

df = pd.read_csv("data/sms.csv")
print("Messages:", len(df), "|", df["label"].value_counts().to_dict())

X_train, X_test, y_train, y_test = train_test_split(
    df["text"], df["label"], test_size=0.25, random_state=42, stratify=df["label"])

clf = make_pipeline(TfidfVectorizer(lowercase=True), MultinomialNB())
clf.fit(X_train, y_train)
pred = clf.predict(X_test)
print("Accuracy:", round(accuracy_score(y_test, pred) * 100, 1), "%")
print("Confusion matrix [ham, spam]:")
print(confusion_matrix(y_test, pred, labels=["ham", "spam"]))

mine = ["Win a free iPhone now, click the link", "Class at 5 pm in room 204", "Your loan is approved, apply today"]
for text, label in zip(mine, clf.predict(mine)):
    print(f"{label:4} <- {text}")
