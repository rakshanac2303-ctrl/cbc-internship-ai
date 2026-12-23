# day-10/tiny_rag.py  - run:  python day-10/tiny_rag.py
# RAG = Retrieve the best note, then Answer only from it. Low score -> say "I do not know".
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

notes = [l.strip() for l in open("data/notes.txt") if l.strip()]
vec = TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), sublinear_tf=True)
N = vec.fit_transform(notes)
MIN_SCORE = 0.25

def answer(question):
    scores = cosine_similarity(vec.transform([question]), N)[0]
    i = scores.argmax()
    if scores[i] < MIN_SCORE:
        return "I do not know from these notes.", None, scores[i]
    return notes[i], i + 1, scores[i]

for q in ["What time does the canteen open?", "How many books can I borrow?", "Who won the cricket match yesterday?"]:
    text, line, score = answer(q)
    src = f"(notes line {line}, score {score:.2f})" if line else f"(best score {score:.2f} is below {MIN_SCORE})"
    print(f"Q: {q}\nA: {text} {src}\n")

# The prompt you would send to an LLM with the retrieved note:
text, line, _ = answer("How many books can I borrow?")
print("LLM prompt:\nAnswer only from this note. If it is not there, say I do not know.\nNote: " + text + "\nQuestion: How many books can I borrow?")
