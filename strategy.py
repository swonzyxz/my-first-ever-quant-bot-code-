mport numpy as np

# 1. Parameters
dip_threshold = 0.04      
minimum_volume = 20_000_000

# 2. Market Data 
    {
        "symbol": "BTC", 
        "daily_volume": 59_000_000, 
        "trend_positive": True,
        "high_24h": 100_000.0,
        "current_price": 95_000.0   #
    },
    {
        "symbol": "SOL", 
        "daily_volume": 24_000_000, 
        "trend_positive": True,
        "high_24h": 170.0,
        "current_price": 168.0      
    }
]

# 3. Filtering Rules 
selected_coins = [
    coin["symbol"] for coin in market_data
    if coin["daily_volume"] > minimum_volume 
    and coin["trend_positive"] == True
    and ((coin["high_24h"] - coin["current_price"]) / coin["high_24h"]) >= dip_threshold
]

print("Selected Coins:", selected_coins)

# 4. Dynamic Portfolio Weights 
if len(selected_coins) > 0:
    count = len(selected_coins)
    weights = np.full(count, 1.0 / count)  
    
    print("Portfolio Weights:", weights)
    print(f"Total Capital Allocation: {np.sum(weights) * 100}%")
else:
    print("No coins matched the criteria.")
