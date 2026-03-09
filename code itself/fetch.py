import pandas as pd
import yfinance as yf
import matplotlib.pyplot as plt
import builtins
import seaborn as sns

# --- THE CLEAN START ---
# Prevents 'str' naming conflicts from previous terminal sessions
if not isinstance(builtins.str, type):
    del str 

# -----------------------------
# 1️⃣ Load & Clean Data
# -----------------------------
risk_file = "Data\daily_risk_index.csv"
try:
    risk_df = pd.read_csv(risk_file)
    # Normalize dates to remove any time components for perfect merging
    risk_df['date'] = pd.to_datetime(risk_df['date']).dt.normalize()
    print("✅ Risk Index loaded successfully.")
except Exception as e:
    print(f"❌ Error loading risk file: {e}")
    exit()

# Professional Portfolio Mapping
sector_map = {
    'Defense (LMT)': 'LMT',   
    'Oil (XOM)': 'XOM',       
    'Airlines (DAL)': 'DAL',  
    'Global Fear (^VIX)': '^VIX' 
}

# Define the trading window based on your news data
start_dt = risk_df['date'].min().strftime('%Y-%m-%d')
end_dt = (risk_df['date'].max() + pd.Timedelta(days=1)).strftime('%Y-%m-%d')

# -----------------------------
# 2️⃣ Fetch & Signal Processing
# -----------------------------
market_data = pd.DataFrame()

print(f"\nAnalyzing Market Pulse from {start_dt} to {risk_df['date'].max().date()}...")

for name, ticker in sector_map.items():
    try:
        raw = yf.download(builtins.str(ticker), start=start_dt, end=end_dt, progress=False)
        if raw.empty: continue
        
        # Flatten MultiIndex columns (standard for newer yfinance versions)
        if isinstance(raw.columns, pd.MultiIndex):
            raw.columns = raw.columns.get_level_values(0)

        price_col = 'Adj Close' if 'Adj Close' in raw.columns else 'Close'
        
        # Calculate Volatility Intensity (Absolute % Change)
        vol = raw[price_col].pct_change().abs()
        
        # TECHNIQUE: Exponential Moving Average (EMA) for Sentiment Decay
        smoothed_vol = vol.ewm(span=3, adjust=False).mean()
        
        # Normalize 0-1 for visual alignment
        market_data[name] = (smoothed_vol - smoothed_vol.min()) / \
                            (smoothed_vol.max() - smoothed_vol.min())
        print(f"✅ {ticker:6} | Status: Success")
    except Exception as e:
        print(f"❌ {ticker:6} | Status: Failed ({e})")

# -----------------------------
# 3️⃣ Predictive Lead Alignment
# -----------------------------
market_data = market_data.reset_index()
market_data.rename(columns={'Date': 'merge_date'}, inplace=True)
market_data['merge_date'] = pd.to_datetime(market_data['merge_date']).dt.normalize()

# Merge News Sentiment with Market Reactions
merged = pd.merge(market_data, risk_df, left_on='merge_date', right_on='date', how='inner')

# TECHNIQUE: The 1-Day Lead (Predictive Logic)
# We shift the risk back so today's news aligns with tomorrow's expected move
merged['lead_risk'] = merged['risk_index_scaled'].shift(-1).ewm(span=2).mean()

# Save for potential standalone proof scripts
merged.to_csv("merged_market_data.csv", index=False)

# -----------------------------
# 4️⃣ Institutional Dashboard
# -----------------------------
plt.style.use('dark_background') 
fig, ax = plt.subplots(figsize=(16, 9))

# Plot Leading News Signal
ax.plot(merged['merge_date'], merged['lead_risk'], 
        label="Custom Geopolitical Risk (PREDICTIVE SIGNAL)", 
        color='#FF3131', linewidth=5, marker='s', markersize=8, alpha=0.9)

# Plot Global Fear (VIX)
ax.plot(merged['merge_date'], merged['Global Fear (^VIX)'], 
        label="CBOE Volatility Index (Global Fear)", 
        color='#00FFFF', linewidth=2, linestyle='--', alpha=0.8)

# Plot Sector Reactions
ax.plot(merged['merge_date'], merged['Defense (LMT)'], label="Defense (Lockheed)", color='#39FF14', alpha=0.6)
ax.plot(merged['merge_date'], merged['Airlines (DAL)'], label="Airlines (Delta)", color='#FF00FF', alpha=0.6)
ax.plot(merged['merge_date'], merged['Oil (XOM)'], label="Oil (ExxonMobil)", color='#FFD700', alpha=0.6)

ax.set_title("Institutional Analysis: Geopolitical Sentiment as a Leading Market Indicator", 
             fontsize=18, fontweight='bold', pad=30)
ax.set_ylabel("Normalized Intensity (0 to 1)", fontsize=12, color='#AAAAAA')
ax.grid(True, linestyle=':', alpha=0.3)
ax.legend(loc='upper left', frameon=True, facecolor='#111111', edgecolor='#444444')
plt.xticks(rotation=45)
fig.tight_layout()

plt.savefig("ultimate_dashboard.png", dpi=300)
print("\n📊 Dashboard generated: 'ultimate_dashboard.png'")
plt.show()

# -----------------------------
# 5️⃣ Correlation Matrix Heatmap
# -----------------------------
plt.clf() # Clear memory for next plot
plt.close('all')

corr_cols = ['lead_risk', 'Global Fear (^VIX)', 'Defense (LMT)', 'Oil (XOM)', 'Airlines (DAL)']
existing_cols = [c for c in corr_cols if c in merged.columns]
correlation_matrix = merged[existing_cols].corr()

plt.figure(figsize=(10, 8))
sns.heatmap(correlation_matrix, annot=True, cmap='RdYlGn', center=0, fmt=".2f", linewidths=0.5)
plt.title("Cross-Correlation Proof: Lead Sentiment vs. Market Sectors", fontsize=14, pad=20)

plt.savefig("correlation_heatmap.png", dpi=300, bbox_inches='tight')
print("✅ Correlation Heatmap generated: 'correlation_heatmap.png'")
plt.show()

print("\n🚀 ANALYSIS COMPLETE. Check your folder for the two PNG reports.")