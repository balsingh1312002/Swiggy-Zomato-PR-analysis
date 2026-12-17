"""
Swiggy vs Zomato sentiment analysis

Setup (once):
    pip install pandas vaderSentiment

Input:  mentions.csv  (export from your Google Sheet)
        columns: date, brand, source, text, link, sentiment, theme
        (sentiment and theme can be empty; the script fills them)
Output: mentions_scored.csv, summary_by_brand.csv, summary_by_theme.csv,
        summary_by_week.csv
"""

import pandas as pd
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

INPUT_FILE = "mentions.csv"

# Keywords used to tag themes. Add or edit words as you read your data.
THEMES = {
    "delivery fees": ["fee", "charge", "price", "expensive", "costly", "surge"],
    "delivery time": ["late", "delay", "slow", "fast", "time", "waiting"],
    "food quality": ["cold", "stale", "tasty", "taste", "quality", "fresh"],
    "customer support": ["support", "refund", "complaint", "helpline", "response"],
    "offers": ["offer", "discount", "coupon", "cashback", "deal", "gold", "one"],
    "delivery partner": ["rider", "partner", "driver", "behaviour", "rude"],
}


def clean(df):
    df = df.dropna(subset=["text"]).copy()
    df["text"] = df["text"].astype(str).str.strip()
    df = df[df["text"].str.len() > 10]            # drop very short junk
    df = df.drop_duplicates(subset=["text"])      # drop repeated posts
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df["brand"] = df["brand"].str.strip().str.title()
    return df


def score_sentiment(df):
    analyzer = SentimentIntensityAnalyzer()
    df["score"] = df["text"].apply(lambda t: analyzer.polarity_scores(t)["compound"])

    def label(s):
        if s >= 0.05:
            return "positive"
        if s <= -0.05:
            return "negative"
        return "neutral"

    df["sentiment"] = df["score"].apply(label)
    return df


def tag_theme(text):
    text = text.lower()
    for theme, words in THEMES.items():
        if any(w in text for w in words):
            return theme
    return "other"


def main():
    df = pd.read_csv(INPUT_FILE)
    df = clean(df)
    df = score_sentiment(df)
    df["theme"] = df["text"].apply(tag_theme)

    # Sentiment split per brand (percentages)
    by_brand = (
        pd.crosstab(df["brand"], df["sentiment"], normalize="index") * 100
    ).round(1)
    by_brand["mentions"] = df["brand"].value_counts()

    # Sentiment by theme and brand (average score)
    by_theme = df.pivot_table(
        index="theme", columns="brand", values="score", aggfunc="mean"
    ).round(2)

    # Weekly trend (average score and mention count)
    df["week"] = df["date"].dt.to_period("W").astype(str)
    by_week = (
        df.groupby(["week", "brand"])
        .agg(avg_score=("score", "mean"), mentions=("text", "count"))
        .round(2)
        .reset_index()
    )

    df.to_csv("mentions_scored.csv", index=False)
    by_brand.to_csv("summary_by_brand.csv")
    by_theme.to_csv("summary_by_theme.csv")
    by_week.to_csv("summary_by_week.csv", index=False)

    print("\nSentiment split by brand (%):\n", by_brand)
    print("\nAverage score by theme:\n", by_theme)
    print("\nDone. Open the CSV files in Excel or Power BI.")


if __name__ == "__main__":
    main()
