"""Student marks analysis with pandas and matplotlib.

Run:
    python marks.py
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

data = {
    "student": ["Raghu", "Priya", "Arun", "Sita", "Kiran"],
    "maths": [85, 92, 65, 45, 76],
    "science": [78, 88, 70, 52, 82],
    "english": [90, 95, 60, 48, 74],
}
df = pd.DataFrame(data)

subjects = ["maths", "science", "english"]
df["total"] = df[subjects].sum(axis=1)
df["average"] = df[subjects].mean(axis=1).round(2)
df["result"] = np.where(df["average"] >= 50, "Pass", "Fail")

print(df)

topper = df.loc[df["total"].idxmax()]
print(f"\nTopper: {topper['student']} with {topper['total']} marks")

print("\nSubject averages:")
print(df[subjects].mean().round(2))

# Bar chart of average marks
plt.figure(figsize=(8, 5))
plt.bar(df["student"], df["average"], color="orange")
plt.title("Average Marks by Student")
plt.xlabel("Student")
plt.ylabel("Average Marks")
plt.tight_layout()
plt.savefig("average_marks.png")
plt.show()
