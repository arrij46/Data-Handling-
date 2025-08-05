# Seaborn: Statistical Plots

import matplotlib.pyplot as plt
import seaborn as sns

# Load sample dataset
df = sns.load_dataset("titanic")
print("Sample Titanic Data:\n", df.head())

# Countplot barplot
plt.figure(figsize=(6, 4))
sns.countplot(x="class", hue="sex", data=df)
plt.title("Passenger Class by Gender")
plt.tight_layout()
plt.show()

# Boxplot
plt.figure(figsize=(6, 4))
sns.boxplot(x="sex", y="age", data=df)
plt.title("Age Distribution by Gender")
plt.tight_layout()
plt.show()

# Heatmap of correlations
plt.figure(figsize=(6, 4))
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.show()
