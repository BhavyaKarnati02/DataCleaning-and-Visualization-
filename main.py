import pandas as pd

df = pd.read_csv("dataset/layoffs.csv")

# Missing values
df["location"] = df["location"].fillna("Unknown")
df["industry"] = df["industry"].fillna("Unknown")
df["source"] = df["source"].fillna("Unknown")
df["stage"] = df["stage"].fillna("Unknown")
df["country"] = df["country"].fillna("Unknown")

df["total_laid_off"] = df["total_laid_off"].fillna(df["total_laid_off"].median())
df["percentage_laid_off"] = df["percentage_laid_off"].fillna(df["percentage_laid_off"].median())
df["funds_raised"] = df["funds_raised"].fillna(df["funds_raised"].median())

# Date conversion
df["date"] = pd.to_datetime(df["date"])

print(df.dtypes)
df.to_csv("dataset/cleaned_layoffs.csv", index=False)

print("Cleaned dataset saved successfully!")