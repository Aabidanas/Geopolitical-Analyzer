import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# -----------------------------
# 1️⃣ Load the Merged Data
# -----------------------------
# This script assumes you have saved your 'merged' dataframe from the previous step
# If you haven't saved it yet, ensure you run your main pipeline first.
try:
    # We'll reload the risk and stock data to recreate the 'merged' set if needed
    risk_df = pd.read_csv("daily_risk_index.csv")
    risk_df['date'] = pd.to_datetime(risk_df['date'])
    
    # Assuming 'merged_data.csv' was saved in your previous run
    # If not, this script uses the standard column names we've established
    df = pd.read_csv("merged_market_data.csv") 
    df['merge_date'] = pd.to_datetime(df['merge_date'])
except FileNotFoundError:
    print("❌ Error: 'merged_market_data.csv' not found.")
    print("💡 Tip: Add 'merged.to_csv(\"merged_market_data.csv\", index=False)' to your main script.")
    exit()

# -----------------------------
# 2️⃣ Heatmap Preparation
# -----------------------------
# Selecting the key "Lead" and "Reaction" columns
# 'lead_risk' is yesterday's news; the others are today's market moves
corr_cols = [
    'lead_risk', 
    'Global Fear (^VIX)', 
    'Defense (LMT)', 
    'Oil (XOM)', 
    'Airlines (DAL)'
]

# Filtering for only the columns that exist in your file
existing_cols = [c for c in corr_cols if c in df.columns]
correlation_matrix = df[existing_cols].corr()

# -----------------------------
# 3️⃣ Professional Visualization
# -----------------------------
plt.figure(figsize=(12, 10))
plt.style.use('dark_background') # Maintains the "Bloomberg" aesthetic

# Create the heatmap
sns.heatmap(
    correlation_matrix, 
    annot=True,            # Show the correlation numbers
    cmap='RdYlGn',         # Red = Negative, Yellow = Neutral, Green = Positive
    center=0,              # Ensures 0 is the neutral color
    fmt=".2f",             # Two decimal places
    linewidths=1,          # Add lines between squares
    cbar_kws={"label": "Correlation Strength"},
    square=True            # Keep the boxes perfectly square
)

# Formatting
plt.title("Institutional Proof: Cross-Correlation Matrix\n(Leading Geopolitical Signal vs. Market Reactions)", 
          fontsize=16, fontweight='bold', pad=25)
plt.xticks(rotation=45, ha='right')
plt.yticks(rotation=0)
plt.tight_layout()

# Save the proof
plt.savefig("geopolitical_correlation_proof.png", dpi=300)
print("📊 Success! Heatmap saved as 'geopolitical_correlation_proof.png'")
plt.show()

# -----------------------------
# 4️⃣ Executive Analysis (Printed Proof)
# -----------------------------
print("\n" + "="*50)
print("       EXECUTIVE SUMMARY: PREDICTIVE ALPHA")
print("="*50)
if 'lead_risk' in correlation_matrix.columns:
    risk_corrs = correlation_matrix['lead_risk'].sort_values(ascending=False)
    for index, value in risk_corrs.items():
        if index == 'lead_risk': continue
        strength = "Strong" if abs(value) > 0.6 else "Moderate" if abs(value) > 0.3 else "Weak"
        direction = "Positive (Follows Risk)" if value > 0 else "Inverse (Heads Opposite)"
        print(f"🔹 {index:20} | Score: {value:+.2f} | {strength} {direction}")
print("="*50)