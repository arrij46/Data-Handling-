# Plotly: Interactive Plots 

import seaborn as sns
import plotly.express as px

# Load sample dataset
df = sns.load_dataset("titanic")
print("Sample Titanic Data:\n", df.head())

# Scatter Plot
fig = px.scatter(df, x="age", y="fare", color="sex",
                 title="Fare vs Age (colored by gender)",
                 labels={"fare": "Fare ($)", "age": "Age"})
fig.show()

# Pie Chart
survival_pie = df["survived"].value_counts().rename({0: "No", 1: "Yes"})
fig = px.pie(names=survival_pie.index, values=survival_pie.values,
             title="Survival Pie Chart")
fig.show()

# Interactive Bar Chart
fig = px.bar(df["embarked"].value_counts().reset_index(),
             x="index", y="embarked", labels={"index": "Embarkation Port", "embarked": "Count"},
             title="Passengers by Embarkation Port")
fig.show()
