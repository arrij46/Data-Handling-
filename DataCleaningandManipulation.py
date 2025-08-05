import pandas as pd
import numpy as np

# --- Sample raw data with issues ---
data = {
    "Name": ["Ali", "Sara", "John", "Ali", None],
    "Age": [25, 30, np.nan, 25, 22],
    "City": ["Lahore", "Islamabad", "Karachi", "Lahore", None],
    "Score": [88, 92, 85, 88, "Ninety"]
}

df = pd.DataFrame(data)
print("Raw DataFrame:\n", df)

# --- 1. Handling Missing Data ---

# Check for missing values
print("\nMissing Values:\n", df.isnull())

# Drop rows with any NaN
print("\nDrop rows with missing values:\n", df.dropna())

# Fill missing values
df_filled = df.fillna({
    "Name": "Unknown",
    "Age": df["Age"].mean(),
    "City": "Unknown"
})
print("\nFill missing values:\n", df_filled)

# --- 2. Data Type Conversion ---
# Before converting 'Score' column
print("\nOriginal Score column:\n", df["Score"])

# Convert 'Score' to numeric, coercing errors
df["Score"] = pd.to_numeric(df["Score"], errors='coerce')
print("\nConverted Score column:\n", df["Score"])

# --- 3. Removing Duplicates ---
print("\nRemove duplicate rows:\n", df.drop_duplicates())

# --- 4. Renaming Columns ---
df_renamed = df.rename(columns={
    "Name": "FullName",
    "City": "CityName"
})
print("\nRenamed Columns:\n", df_renamed)

# --- 5. Changing Case ---
df["Name"] = df["Name"].str.upper()
print("\nNames in uppercase:\n", df["Name"])

# --- 6. String Operations ---
df["City"] = df["City"].str.strip()  # Remove whitespace
print("\nStripped City Names:\n", df["City"])

# --- 7. Replacing Values ---
df["City"] = df["City"].replace("Lahore", "LAH")
print("\nCity column after replacing 'Lahore':\n", df["City"])

# --- 8. Binning / Bucketing Age ---
df["Age Group"] = pd.cut(df["Age"], bins=[0, 18, 30, 50],
                         labels=["Teen", "Young Adult", "Adult"])
print("\nAge Groups:\n", df[["Age", "Age Group"]])

# --- 9. Apply Function ---
def age_category(age):
    if pd.isnull(age):
        return "Unknown"
    elif age < 18:
        return "Teen"
    elif age < 30:
        return "Young"
    else:
        return "Adult"

df["Age Category"] = df["Age"].apply(age_category)
print("\nApply custom age category:\n", df[["Age", "Age Category"]])

# --- 10. Filtering and Conditional Updates ---
df.loc[df["Age"] < 25, "Score"] = df["Score"].fillna(70)
print("\nUpdate Score where Age < 25:\n", df)
