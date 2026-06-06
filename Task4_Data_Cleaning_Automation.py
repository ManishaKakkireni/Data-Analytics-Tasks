
import pandas as pd

df = pd.read_csv("raw_data.csv")

df.drop_duplicates(inplace=True)
df.fillna(df.mean(numeric_only=True), inplace=True)

report = {
    "Rows": len(df),
    "Columns": len(df.columns),
    "Missing Values": df.isnull().sum().sum()
}

print(report)

df.to_csv("cleaned_data.csv", index=False)
