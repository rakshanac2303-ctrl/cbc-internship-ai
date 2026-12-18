# day-02/explore.py - run: python day-02/explore.py
import pandas as pd

df = pd.read_csv("data/students.csv")

print("Rows, columns:", df.shape)
print(df.head(5).to_string(index=False))
print("\nMissing values per column:")
print(df.isna().sum().to_string())
print("\nAverage score:", round(df["score"].mean(), 1))
print("Students who passed:", int(df["passed"].sum()), "of", len(df))
print("\nStudents per branch:")
print(df["branch"].value_counts().to_string())
print("\nAverage score per branch:")
print(df.groupby("branch")["score"].mean().round(1).sort_values(ascending=False).to_string())
