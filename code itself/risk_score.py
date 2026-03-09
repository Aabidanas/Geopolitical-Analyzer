import pandas as pd
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

# Load your new headlines (v2 with descriptions is best!)
df = pd.read_csv("news_headlines.csv")

# Initialize VADER
analyzer = SentimentIntensityAnalyzer()

# 1️⃣ Custom Geopolitical Lexicon
# VADER is general; we want it to be "scared" of war-specific words
war_weights = {
    'missile': -4.0,
    'strike': -3.5,
    'killed': -4.0,
    'explosion': -4.0,
    'sanctions': -2.5,
    'conflict': -2.0,
    'war': -4.0,
    'nuclear': -4.5,
    'attack': -3.5
}
analyzer.lexicon.update(war_weights)

# 2️⃣ Calculate Sentiment
def get_risk_score(text):
    scores = analyzer.polarity_scores(str(text))
    compound = scores['compound']
    # We only care about RISK (negative sentiment)
    # If the news is positive (peace), risk is 0. 
    return abs(min(0, compound)) 

df['risk_score'] = df['headline'].apply(get_risk_score)

# -----------------------------
# 3️⃣ Advanced Aggregation
# -----------------------------
# We compute both the SUM (volume of news) and MEAN (intensity of news)
daily_risk = df.groupby('date')['risk_score'].agg(['sum', 'mean']).reset_index()

# The "Ultimate Risk Index" = Intensity * Volume
# This ensures that one massive event or many small events both show up
daily_risk['combined_risk'] = daily_risk['mean'] * daily_risk['sum']

# -----------------------------
# 4️⃣ Normalization (The "Spike" Fix)
# -----------------------------
# Scaling to 0-1 for your graph
daily_risk['risk_index_scaled'] = (daily_risk['combined_risk'] - daily_risk['combined_risk'].min()) / \
                                 (daily_risk['combined_risk'].max() - daily_risk['combined_risk'].min())

# 5️⃣ Save
daily_risk.to_csv("daily_risk_index.csv", index=False)

print("✅ Advanced Geopolitical Risk Index Saved.")
print(daily_risk[['date', 'risk_index_scaled']].head())