import requests
import json
from datetime import datetime

SYMBOLS = ["BTCUSDT", "ETHUSDT", "SOLUSDT"]

def fetch_data(symbol):
    data = {}
    try:
        # Open Interest
        oi_url = f"https://fapi.binance.com/fapi/v1/openInterest?symbol={symbol}"
        oi_res = requests.get(oi_url, timeout=10).json()
        data["openInterest"] = float(oi_res.get("openInterest", 0))
        
        # Funding Rate
        fr_url = f"https://fapi.binance.com/fapi/v1/premiumIndex?symbol={symbol}"
        fr_res = requests.get(fr_url, timeout=10).json()
        data["fundingRate"] = float(fr_res.get("lastFundingRate", 0))
    except Exception as e:
        print(f"Error: {e}")
    return data

def main():
    results = {
        "lastUpdated": datetime.utcnow().isoformat() + "Z",
        "symbols": {}
    }
    
    for sym in SYMBOLS:
        results["symbols"][sym] = fetch_data(sym)
        results["symbols"][sym]["signal"] = "NEUTRAL"
    
    with open("data.json", "w") as f:
        json.dump(results, f, indent=2)
    
    print("Scan complete.")

if __name__ == "__main__":
    main()
