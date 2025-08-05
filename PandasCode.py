import pandas as pd

# --- Series Creation ---
s = pd.Series([10, 20, 30], index=["a", "b", "c"])
print("Series:\n", s)
print("Access element with label 'b':", s["b"])

# --- DataFrame Creation ---
data = {
    "Name": ["Ali", "Sara", "John"],
    "Age": [25, 30, 28],
    "City": ["Lahore", "Islamabad", "Karachi"]
}
df = pd.DataFrame(data)
print("\nDataFrame:\n", df)

# --- Accessing Data ---
print("\nSingle column - Name:\n", df["Name"])
print("First row (iloc):\n", df.iloc[0])
print("Row by condition (Age > 28):\n", df[df["Age"] > 28])

# --- Adding / Updating Columns ---
df["Country"] = "Pakistan"
df["Age Plus 5"] = df["Age"] + 5
print("\nDataFrame with new columns:\n", df)

# --- Removing Columns or Rows ---
df_dropped = df.drop(columns=["Age Plus 5"])
print("\nAfter dropping a column:\n", df_dropped)

# --- Reading from CSV ---
# df_csv = pd.read_csv("datasets/sample.csv")  # Uncomment if sample.csv exists
# print("\nData from CSV:\n", df_csv)

# --- Summary and Info ---
print("\nSummary Statistics:\n", df.describe())
print("Data Types:\n", df.dtypes)
print("Info:")
df.info()

# --- Sorting ---
print("\nSorted by Age:\n", df.sort_values(by="Age", ascending=False))

# --- Handling Missing Data ---
df_missing = pd.DataFrame({
    "Name": ["A", "B", "C"],
    "Score": [90, None, 85]
})
print("\nWith Missing Data:\n", df_missing)
print("Fill NaN with 0:\n", df_missing.fillna(0))
print("Drop rows with NaN:\n", df_missing.dropna())

# --- GroupBy and Aggregation ---
data = {
    "Department": ["Sales", "Sales", "HR", "HR", "HR"],
    "Salary": [3000, 3500, 4000, 4200, 3900]
}
df_group = pd.DataFrame(data)
print("\nGroupBy Department:\n", df_group.groupby("Department")["Salary"].mean())

# --- Merging DataFrames ---
df1 = pd.DataFrame({"ID": [1, 2], "Name": ["Alice", "Bob"]})
df2 = pd.DataFrame({"ID": [1, 2], "Score": [88, 92]})
merged = pd.merge(df1, df2, on="ID")
print("\nMerged DataFrame:\n", merged)

# --- Concatenation ---
df_a = pd.DataFrame({"Name": ["Tom", "Jerry"], "Age": [5, 7]})
df_b = pd.DataFrame({"Name": ["Spike", "Tyke"], "Age": [9, 2]})
concatenated = pd.concat([df_a, df_b], ignore_index=True)
print("\nConcatenated DataFrame:\n", concatenated)

# --- Value Counts & Unique ---
print("\nUnique Cities:\n", df["City"].unique())
print("City Value Counts:\n", df["City"].value_counts())

# --- Renaming Columns ---
df_renamed = df.rename(columns={"Name": "Full Name", "Age": "Years"})
print("\nRenamed Columns:\n", df_renamed)

# --- Resetting & Setting Index ---
df_indexed = df.set_index("Name")
print("\nDataFrame with Name as index:\n", df_indexed)
print("Reset index:\n", df_indexed.reset_index())

# --- Exporting Data ---
# df.to_csv("output.csv", index=False)
# df.to_excel("output.xlsx", index=False)
