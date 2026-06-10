import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
df = pd.read_csv("dataset/cleaned_layoffs.csv")

# Convert date column
df["date"] = pd.to_datetime(df["date"])

# -----------------------------------
# 1. Top 10 Companies by Layoffs
# -----------------------------------

top_companies = (
    df.groupby("company")["total_laid_off"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(10, 6))

top_companies.plot(kind="barh")

plt.title("Top 10 Companies by Layoffs")
plt.xlabel("Total Employees Laid Off")
plt.ylabel("Company")

plt.tight_layout()

plt.savefig("images/top_companies.png")

plt.close()

# -----------------------------------
# 2. Top 10 Countries by Layoffs
# -----------------------------------

top_countries = (
    df.groupby("country")["total_laid_off"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(10, 6))

top_countries.plot(kind="barh")

plt.title("Top 10 Countries by Layoffs")
plt.xlabel("Total Employees Laid Off")
plt.ylabel("Country")

plt.tight_layout()

plt.savefig("images/top_countries.png")

plt.close()

# -----------------------------------
# 3. Layoffs Over Time
# -----------------------------------

layoffs_by_year = (
    df.groupby(df["date"].dt.year)["total_laid_off"]
    .sum()
)

plt.figure(figsize=(10, 6))

layoffs_by_year.plot(
    kind="line",
    marker="o"
)

plt.title("Layoffs Over Time")
plt.xlabel("Year")
plt.ylabel("Total Employees Laid Off")

plt.grid(True)

plt.tight_layout()

plt.savefig("images/layoffs_over_time.png")

plt.close()

# -----------------------------------
# 4. Top Industries by Layoffs
# -----------------------------------

industry_layoffs = (
    df.groupby("industry")["total_laid_off"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(10, 6))

industry_layoffs.plot(kind="barh")

plt.title("Top 10 Industries by Layoffs")
plt.xlabel("Total Employees Laid Off")
plt.ylabel("Industry")

plt.tight_layout()

plt.savefig("images/industry_layoffs.png")

plt.close()

print("All visualizations created successfully!")
print("Saved in images folder:")
print("- top_companies.png")
print("- top_countries.png")
print("- layoffs_over_time.png")
print("- industry_layoffs.png")