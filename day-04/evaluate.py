# day-04/evaluate.py  - run:  python day-04/evaluate.py
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import confusion_matrix, classification_report, accuracy_score

iris = load_iris()
X_train, X_test, y_train, y_test = train_test_split(iris.data, iris.target, test_size=0.2, random_state=42)

model = DecisionTreeClassifier(random_state=42).fit(X_train, y_train)
pred = model.predict(X_test)

print("Confusion matrix (rows = real class, columns = predicted):")
print(confusion_matrix(y_test, pred))
print()
print(classification_report(y_test, pred, target_names=iris.target_names))

# Overfitting check: a very deep tree on a tiny train set
small = DecisionTreeClassifier(random_state=0).fit(X_train[:15], y_train[:15])
print("Tiny train set -> train accuracy:", round(accuracy_score(y_train[:15], small.predict(X_train[:15])) * 100, 1), "%",
      "| test accuracy:", round(accuracy_score(y_test, small.predict(X_test)) * 100, 1), "%")
