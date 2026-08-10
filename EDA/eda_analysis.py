import pandas as pd
import matplotlib.pyplot as plt
import os

# Create folder for charts
os.makedirs("visualizations", exist_ok=True)

# Load dataset
df = pd.read_csv("books_dataset.csv")

print("=" * 60)
print("DATASET PREVIEW")
print("=" * 60)
print(df.head())

print("\n" + "=" * 60)
print("DATASET INFORMATION")
print("=" * 60)
print(df.info())

print("\n" + "=" * 60)
print("MISSING VALUES")
print("=" * 60)
print(df.isnull().sum())

# Clean Price column
df["Price"] = (
    df["Price"]
    .astype(str)
    .str.replace("£", "", regex=False)
    .str.replace("Â", "", regex=False)
)

df["Price"] = pd.to_numeric(df["Price"], errors="coerce")

print("\n" + "=" * 60)
print("SUMMARY STATISTICS")
print("=" * 60)
print(df.describe())

# -----------------------------
# Chart 1: Rating Distribution
# -----------------------------
plt.figure(figsize=(8,5))
df["Rating"].value_counts().sort_index().plot(kind="bar")
plt.title("Book Rating Distribution")
plt.xlabel("Rating")
plt.ylabel("Number of Books")
plt.tight_layout()
plt.savefig("visualizations/rating_distribution.png")
plt.close()

# -----------------------------
# Chart 2: Availability
# -----------------------------
plt.figure(figsize=(6,4))
df["Availability"].value_counts().plot(kind="bar")
plt.title("Book Availability")
plt.xlabel("Availability")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("visualizations/availability_chart.png")
plt.close()

# -----------------------------
# Chart 3: Price Distribution
# -----------------------------
plt.figure(figsize=(8,5))
plt.hist(df["Price"], bins=20)
plt.title("Price Distribution")
plt.xlabel("Price (£)")
plt.ylabel("Number of Books")
plt.tight_layout()
plt.savefig("visualizations/price_distribution.png")
plt.close()

# -----------------------------
# Chart 4: Average Price by Rating
# -----------------------------
avg_price = df.groupby("Rating")["Price"].mean()

plt.figure(figsize=(8,5))
avg_price.plot(kind="bar")
plt.title("Average Book Price by Rating")
plt.xlabel("Rating")
plt.ylabel("Average Price (£)")
plt.tight_layout()
plt.savefig("visualizations/average_price_by_rating.png")
plt.close()

print("\nAnalysis Completed Successfully!")
print("Charts saved in the 'visualizations' folder.")