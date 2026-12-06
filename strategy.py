mport numpy as np

# 1. Parameters
dip_threshold = 0.04       # Minimum %4 dip (geri çekilme) şartı
minimum_volume = 20_000_000

# 2. Market Data (Fiyat ve zirve verileri eklendi)
market_data = [
    {
        "symbol": "BTC", 
        "daily_volume": 59_000_000, 
        "trend_positive": True,
        "high_24h": 100_000.0,
        "current_price": 95_000.0   # Zirveden %5 düşmüş (Şartı sağlar)
    },
    {
        "symbol": "SOL", 
        "daily_volume": 24_000_000, 
        "trend_positive": True,
        "high_24h": 170.0,
        "current_price": 168.0      # Zirveden %1.17 düşmüş (Şartı sağlamaz, elenir)
    }
]

# 3. Filtering Rules (Hacim + Trend + Dip Threshold kontrolü)
selected_coins = [
    coin["symbol"] for coin in market_data
    if coin["daily_volume"] > minimum_volume 
    and coin["trend_positive"] == True
    and ((coin["high_24h"] - coin["current_price"]) / coin["high_24h"]) >= dip_threshold
]

print("Selected Coins:", selected_coins)

# 4. Dynamic Portfolio Weights (Seçilen coin sayısına göre otomatik ve güvenli dağıtım)
if len(selected_coins) > 0:
    count = len(selected_coins)
    weights = np.full(count, 1.0 / count)  # Sadece BTC seçildiği için [1.0] olur
    
    print("Portfolio Weights:", weights)
    print(f"Total Capital Allocation: {np.sum(weights) * 100}%")
else:
    print("No coins matched the criteria.")
