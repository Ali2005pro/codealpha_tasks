import pandas as pd
from textblob import TextBlob
import matplotlib.pyplot as plt
import os

# Create folder for charts
os.makedirs("visualizations", exist_ok=True)

# Load dataset
df = pd.read_csv("reviews.csv")

# Function to classify sentiment
def get_sentiment(review):
    polarity = TextBlob(str(review)).sentiment.polarity

    if polarity > 0:
        return "Positive"
    elif polarity < 0:
        return "Negative"
    else:
        return "Neutral"

# Apply sentiment analysis
df["Sentiment"] = df["Review"].apply(get_sentiment)

# Save results
df.to_csv("sentiment_results.csv", index=False)

# Display summary
print("=" * 50)
print("Sentiment Analysis Results")
print("=" * 50)
print(df)

print("\nSentiment Counts:")
print(df["Sentiment"].value_counts())

# Pie Chart
plt.figure(figsize=(6,6))
df["Sentiment"].value_counts().plot(
    kind="pie",
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Sentiment Distribution")
plt.ylabel("")
plt.tight_layout()
plt.savefig("visualizations/sentiment_pie_chart.png")
plt.close()

# Bar Chart
plt.figure(figsize=(6,4))
df["Sentiment"].value_counts().plot(kind="bar")
plt.title("Sentiment Count")
plt.xlabel("Sentiment")
plt.ylabel("Number of Reviews")
plt.tight_layout()
plt.savefig("visualizations/sentiment_bar_chart.png")
plt.close()

print("\nCharts saved successfully!")
print("Results saved as sentiment_results.csv")