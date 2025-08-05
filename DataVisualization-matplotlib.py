# Matplotlib

import matplotlib.pyplot as plt
import seaborn as sns

# Load sample dataset
df = sns.load_dataset("titanic")
print("Sample Titanic Data:\n", df.head())

# Line Plot
plt.figure(figsize=(6, 4))
plt.plot(df["age"].dropna().sort_values().values[:10], marker='o')
plt.title("Age (First 10 Non-NaN Values)")
plt.xlabel("Index")
plt.ylabel("Age")
plt.grid(True)
plt.tight_layout()
plt.show()

# Bar Plot
survived_counts = df["survived"].value_counts()
plt.bar(survived_counts.index, survived_counts.values, color=["red", "green"])
plt.xticks([0, 1], ["Did not Survive", "Survived"])
plt.title("Survival Counts")
plt.tight_layout()
plt.show()

# Histogram
plt.hist(df["age"].dropna(), bins=20, color="skyblue", edgecolor="black")
plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Count")
plt.tight_layout()
plt.show()
