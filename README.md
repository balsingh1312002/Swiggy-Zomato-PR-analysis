# Swiggy vs Zomato: Public Sentiment Analysis

A PR research project that compares public sentiment toward Swiggy and Zomato, finds the themes behind praise and complaints, and turns the results into PR recommendations.

> **Data note:** The example figures in the portfolio page are simulated to demonstrate the method and report format. The script works on any real mentions you collect in the same format.

## Question

How does the public talk about Swiggy compared with Zomato, which themes drive positive and negative sentiment, and what should a PR team do about it?

## Method

1. **Collect** public mentions from Google News, Reddit, YouTube comments and Play Store reviews into a Google Sheet.
2. **Clean** the data: remove empty rows, very short comments and duplicates, and standardise dates and brand names.
3. **Score sentiment** with VADER (compound score from -1 to +1). A score of 0.05 or above is positive, -0.05 or below is negative, and anything between is neutral.
4. **Tag themes** by keyword: delivery fees, delivery time, food quality, customer support, offers and delivery partners.
5. **Summarise** by brand, by theme and by week.
6. **Validate** by checking 50 random rows by hand against VADER's labels.

## Tools

Python, pandas, VADER (vaderSentiment), Google Sheets, Google Alerts, Power BI or Tableau Public (for the dashboard).

## Project files

| File | Purpose |
|---|---|
| `sentiment_analysis.py` | Cleans, scores, tags and summarises the data |
| `mentions.csv` | Your input data (not included; see format below) |
| `README.md` | This file |

## Input format

`mentions.csv` needs these columns:

```
date, brand, source, text, link, sentiment, theme
```

`sentiment` and `theme` can be left empty. The script fills them in.

## How to run

```bash
pip install pandas vaderSentiment
python sentiment_analysis.py
```

## Output files

- `mentions_scored.csv`: every mention with its score, sentiment label and theme
- `summary_by_brand.csv`: positive, neutral and negative percentages per brand
- `summary_by_theme.csv`: average sentiment score per theme and brand
- `summary_by_week.csv`: weekly average score and mention count per brand

## Limitations

- VADER works best on English text. Tamil and Hinglish comments are scored poorly, so exclude them or label them by hand.
- Keyword theme tagging assigns one theme per comment and can miss context or sarcasm.
- Public posts over a short period are not a representative survey of all customers.
- The 0.05 threshold is a common default, not a perfect cutoff.

## Next steps

- Collect a larger real dataset across more sources
- Compare VADER with a transformer-based sentiment model
- Build an interactive dashboard in Power BI or Tableau Public

## Author

Balsingh H, BE Computer Science, aspiring PR research analyst.
Contact: balsingh1312002@gmail.com
