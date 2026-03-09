import requests
import pandas as pd

api_key = "bccf7232673c4d59a104142b6be474ca"

# 1. Focus on HIGH-QUALITY sources only
# This filters out random blogs and low-quality noise
trusted_sources = "reuters,associated-press,al-jazeera-english,bbc-news,bloomberg,the-wall-street-journal,financial-times"

# 2. Refined Keyword Query
# We use quotes for "exact match" phrases to increase relevancy
keywords = '(war OR missile OR "military strike" OR sanctions) AND (Gulf OR "Middle East" OR Iran OR UAE)'

url = (
    f"https://newsapi.org/v2/everything?"
    f"q={keywords}&"
    f"sources={trusted_sources}&"
    f"language=en&"
    f"sortBy=relevancy&" # Sort by relevancy instead of date to get the big stories
    f"from=2026-02-20&"
    f"to=2026-03-09&"
    f"pageSize=100&"
    f"apiKey={api_key}"
)

response = requests.get(url)
data = response.json()

if data.get('status') != 'ok':
    print(f"Error: {data.get('message')}")
else:
    headlines = []
    # 3. Use 'description' as well as 'title'
    # Sometimes the title is vague, but the description has the 'Risk' text
    for article in data.get('articles', []):
        full_text = f"{article['title']}. {article.get('description', '')}"
        headlines.append({
            "date": article['publishedAt'][:10],
            "headline": full_text, # Combined text for better sentiment analysis
            "source": article['source']['name']
        })

    df = pd.DataFrame(headlines)
    
    # 4. Remove exact duplicates (common when multiple agencies report the same wire)
    df = df.drop_duplicates(subset=['headline'])
    
    print(f"✅ Collected {len(df)} high-quality headlines.")
    print(df.head())

    df.to_csv("Data\news_headlines.csv", index=False)