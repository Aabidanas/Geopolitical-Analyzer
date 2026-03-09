# 🚀 Predictive Geopolitical Alpha Model
**NLP-Driven Sentiment Analysis & Market Lead-Lag Prediction**

## 📖 Project Overview
This project quantifies geopolitical risk from global news headlines and evaluates its predictive power over global market volatility (^VIX) and specific sectors (Defense, Oil, and Airlines). 

By implementing a **1-Day Lead-Lag model**, I demonstrated that geopolitical sentiment serves as a leading indicator for market fear, often pricing in "rumors" 24 hours before peak volatility.

## 🧠 Key Technical Features
* **NLP Sentiment Engine:** Utilized a custom-weighted VADER model to process real-time news headlines.
* **Signal Processing:** Applied **Exponential Moving Averages (EMA)** to model sentiment decay and **Min-Max Scaling** for cross-asset comparison.
* **Predictive Modeling:** Proved a **0.53 correlation** with the VIX using lagged time-series analysis.

## 📊 Results & Insights
### The Institutional Dashboard
![Ultimate Dashboard](exports/ultimate_dashboard.png)

* **Anticipatory Trading:** The risk signal consistently leads the VIX, suggesting market participants trade on early news signals.
* **Sector Divergence:** While **Defense (LMT)** correlates positively with risk, **Oil (XOM)** showed an inverse relationship (-0.21). This reveals **"Demand Destruction,"** where the market prioritized recession fears over supply shocks.

### Statistical Proof
![Heatmap](exports/correlation_heatmap.png)

## 🛠️ Installation & Usage
1. Clone the repo: `git clone https://github.com/YOUR_USERNAME/geopolitical-alpha.git`
2. Install dependencies: `pip install -r requirements.txt`
3. Run the analysis: `python main.py`

---
**Author:** Aabid Anas  
*Undergraduate at BITS Pilani, Dubai Campus | BS in Data Science, IIT Madras*