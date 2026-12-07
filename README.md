Crypto Dip & Volume Quant Screener 

Small and light python based quant screener, which screens crypto assets based on their liquidity, positive market trend and price dips, as well as calculates dynamic portfolio weights.

📌 Features
Liquidity Filtering:** Excludes crypto assets with low trading volume, specifying certain daily volume threshold.
Positive Market Trend:** Screens only those assets which have positive market momentum (`trend_positive`).
Price Drop Calculation:** Automatically calculates drop of prices in percents from the high price of the last 24 hours (`high_24h` versus `current_price`) against certain custom threshold.
Capital Allocation:** Automatically calculates equal weighted capital allocation of screened assets using NumPy.

 ⚙️ Tech Stack
- Language:** Python
- Libraries:** NumPy

