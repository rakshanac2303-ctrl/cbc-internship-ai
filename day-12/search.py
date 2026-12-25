# project/search.py  (Day 12) - run:  python project/search.py
# Embed the FAQ once, save it to disk, then search fast.
import os, joblib, pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import make_union
from sklearn.metrics.pairwise import cosine_similarity

HERE = os.path.dirname(os.path.abspath(__file__))
INDEX = os.path.join(HERE, "faq_index.joblib")
FAQ = os.path.join(HERE, "..", "data", "faq.csv")

def build_index():
    faq = pd.read_csv(FAQ)
    vec = make_union(
            TfidfVectorizer(stop_words="english", sublinear_tf=True),                      # whole words
            TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), sublinear_tf=True))    # word pieces: fee ~ fees
    E = vec.fit_transform(faq["question"])          # match the new question to our known questions
    joblib.dump({"vec": vec, "E": E, "faq": faq}, INDEX)
    return joblib.load(INDEX)

_IDX = joblib.load(INDEX) if os.path.exists(INDEX) else build_index()

def search(q, k=3):
    s = cosine_similarity(_IDX["vec"].transform([q]), _IDX["E"])[0]
    top = s.argsort()[::-1][:k]
    f = _IDX["faq"]
    return [(f.answer[i], f.question[i], round(float(s[i]), 2)) for i in top]

if __name__ == "__main__":
    for q in ["exam date", "wifi password", "hostel for girls"]:
        print("Q:", q)
        for ans, src, score in search(q):
            print(f"   {score:.2f}  {src}  ->  {ans}")
