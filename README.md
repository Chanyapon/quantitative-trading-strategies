# Quantitative Trading Strategies

A personal research repository focused on **systematic and quantitative trading strategies**, with an emphasis on **statistical arbitrage, mean reversion, and market-neutral trading**.

This repository is intended for research, experimentation, and strategy prototyping.

---

## 📌 Current Strategy

### BTC–ETH Statistical Arbitrage Scanner

`BTC-ETH-StatArb-Scanner.py` implements a **pairs trading / statistical arbitrage framework** between Bitcoin (BTC) and Ethereum (ETH).

Key concepts applied:
- Log-price transformation
- Spread construction using hedge ratio
- Mean reversion assumption
- Z-score based entry and exit signals
- Market-neutral long/short positioning

This script is designed as a **research scanner**, suitable for:
- Identifying divergence between BTC and ETH
- Monitoring statistical dislocations
- Supporting discretionary or systematic execution layers

---

## ⚙️ Methodology Overview

1. Retrieve historical BTC and ETH price data  
2. Estimate hedge ratio (linear regression)  
3. Construct the price spread  
4. Standardize the spread using rolling Z-score  
5. Generate trading signals based on statistical thresholds  

Typical logic:
- **Short spread** when Z-score is significantly positive  
- **Long spread** when Z-score is significantly negative  
- Exit when spread mean-reverts  

---

## 🧪 Research Use Case

This project is intended for:
- Quantitative research and learning
- Strategy validation and experimentation
- Crypto statistical arbitrage exploration

It is **not production trading code** and does not include execution, risk limits, or capital allocation logic.

---

## 🛠️ Dependencies

```bash
numpy
pandas
scipy
statsmodels
matplotlib
