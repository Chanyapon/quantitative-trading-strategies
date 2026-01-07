# -*- coding: utf-8 -*-
"""
Created on Wed Jan  7 20:21:35 2026

@author: USER
"""

import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# --- CONFIGURATION ---
ASSET_1 = 'BTC-USD' 
ASSET_2 = 'ETH-USD'  
WINDOW = 20  # 20-hour rolling window for signals

def fetch_data():
    """Fetches 3 months of hourly data with MultiIndex fix."""
    print(f"Fetching data for {ASSET_1} and {ASSET_2}...")
    # auto_adjust=False ensures 'Adj Close' is available
    raw_data = yf.download([ASSET_1, ASSET_2], period="3mo", interval="1h", auto_adjust=False)
    
    # Selection logic for MultiIndex dataframes
    if 'Adj Close' in raw_data.columns:
        data = raw_data['Adj Close'].copy()
    else:
        data = raw_data['Close'].copy()
    return data

def get_signals(df):
    """Calculates Spread and Z-Score."""
    # The 'Ratio' is our primary focus for Mean Reversion
    df['Ratio'] = df[ASSET_1] / df[ASSET_2]
    rolling_mean = df['Ratio'].rolling(window=WINDOW).mean()
    rolling_std = df['Ratio'].rolling(window=WINDOW).std()
    df['Z-Score'] = (df['Ratio'] - rolling_mean) / rolling_std
    return df

def plot_correlation_heatmap(df):
    """Adds a professional heat map to the project."""
    plt.figure(figsize=(6, 5))
    # Using .corr() on the price columns
    correlation_matrix = df[[ASSET_1, ASSET_2]].corr()
    sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', vmin=0, vmax=1)
    plt.title(f"Correlation: {ASSET_1} vs {ASSET_2}")
    plt.show()

# --- RUN EXECUTION ---
if __name__ == "__main__":
    prices = fetch_data()
    if not prices.empty:
        # 1. Generate Strategy Math
        data = get_signals(prices)
        
        # 2. Show the Correlation (The 'Why' behind the pair)
        plot_correlation_heatmap(data)
        
        # 3. Print Latest Signal
        latest_z = data['Z-Score'].iloc[-1]
        print(f"\nLATEST Z-SCORE: {latest_z:.2f}")
        if abs(latest_z) > 2:
            print(">>> TRADE ALERT: Mean Reversion Opportunity Detected")
        else:
            print(">>> STATUS: Market in Equilibrium")