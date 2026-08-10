# 😊 CodeAlpha Task 4 - Sentiment Analysis

## Project Overview

This project performs sentiment analysis on customer reviews using Python and the TextBlob library. It classifies each review as **Positive**, **Negative**, or **Neutral**, generates visualizations, and saves the analyzed results to a new CSV file.

---

## Objectives

- Analyze customer reviews using Natural Language Processing (NLP)
- Classify reviews into Positive, Neutral, and Negative sentiments
- Visualize sentiment distribution
- Generate a processed dataset with sentiment labels

---

## Tools & Technologies

- Python
- Pandas
- TextBlob
- Matplotlib

---

## Dataset

The dataset contains customer reviews stored in a CSV file.

### Input File

- `reviews.csv`

### Output File

- `sentiment_results.csv`

---

## Features

- Automatic sentiment classification
- Positive, Neutral, and Negative labeling
- Pie Chart of sentiment distribution
- Bar Chart of sentiment counts
- Export analyzed results to CSV

---

## Project Files

- sentiment_analysis.py
- reviews.csv
- sentiment_results.csv
- requirements.txt
- visualizations/
  - sentiment_pie_chart.png
  - sentiment_bar_chart.png

---

## How to Run

1. Install the required libraries:

```bash
pip install -r requirements.txt
```

2. Download the TextBlob language data:

```bash
python -m textblob.download_corpora
```

3. Run the project:

```bash
python sentiment_analysis.py
```

---

## Expected Output

The program will:

- Read customer reviews from `reviews.csv`
- Analyze the sentiment of each review
- Save the results to `sentiment_results.csv`
- Generate:
  - `sentiment_pie_chart.png`
  - `sentiment_bar_chart.png`

---

## Author

**Ali Ul Murtaza**

CodeAlpha Data Analytics Intern