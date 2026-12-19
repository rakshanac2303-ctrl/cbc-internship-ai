# day-05/save_and_predict.py  - run:  python day-05/save_and_predict.py
# Part 1 trains and saves. Part 2 loads the file like a new program would.
import joblib
from sklearn.datasets import load_iris
from sklearn.tree import DecisionTreeClassifier

iris = load_iris()
model = DecisionTreeClassifier(random_state=42).fit(iris.data, iris.target)
joblib.dump(model, "day-05/model.joblib")
print("Saved day-05/model.joblib")

# ---- Part 2: what predict.py does ----
loaded = joblib.load("day-05/model.joblib")
for flower in ([5.1, 3.5, 1.4, 0.2], [6.0, 2.9, 4.5, 1.5], [6.7, 3.0, 5.2, 2.3]):
    k = loaded.predict([flower])[0]
    print(flower, "->", iris.target_names[k])

# Explain: which measurement matters most?
for name, imp in sorted(zip(iris.feature_names, loaded.feature_importances_), key=lambda x: -x[1]):
    print(f"{name:20} importance {imp:.2f}")
