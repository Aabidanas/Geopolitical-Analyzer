# Geopolitical Analyzer

A Python data analysis pipeline that fetches news headlines, scores daily geopolitical risk, and compares those trends against multi-sector market data. It outputs correlation heatmaps, sector predictions, and summary dashboards.

## Structure
- `code itself/fetch.py` — Collects news headline data
- `code itself/risk_score.py` — Computes the daily geopolitical risk index
- `code itself/data.py` & `4chart.py` — Merges market data and generates visualizations
- `code itself/Data/` — CSV datasets (`daily_risk_index.csv`, `merged_market_data.csv`, `news_headlines.csv`)
- `code itself/Exports/` — Generated charts and dashboards

## Run Locally
```bash
cd "code itself"
pip install -r requirements.txt
```