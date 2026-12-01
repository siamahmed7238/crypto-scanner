import requests
import json
from datetime import datetime

SYMBOLS = [
    {"okx": "BTC-USDT-SWAP", "display": "BTCUSDT"},
    {"okx": "ETH-USDT-SWAP", "display": "ETHUSDT"},
    {"okx": "SOL-USDT-SWAP", "display": "SOLUSDT"}
]

def fetch_data(okx_symbol, display_symbol):
    data = {"openInterest": 0, "fundingRate": 0, "signal": "NEUTRAL"}
    try:
        # Open Interest
        oi_url = f"https://www.okx.com/api/v5/public/open-interest?instType=SWAP&instId={okx_symbol}"
        oi_res = requests.get(oi_url, timeout=10).json()
        if oi_res.get("code") == "0" and oi_res.get("data"):
            data["openInterest"] = float(oi_res["data"][0]["oi"])
        
        # Funding Rate & Signal Logic
        fr_url = f"https://www.okx.com/api/v5/public/funding-rate?instId={okx_symbol}"
        fr_res = requests.get(fr_url, timeout=10).json()
        if fr_res.get("code") == "0" and fr_res.get("data"):
            fr = float(fr_res["data"][0]["fundingRate"])
            data["fundingRate"] = fr
            
            # সিগন্যাল লজিক (এখানে 0.0005 থেকে কমিয়ে 0.00005 করা হয়েছে)
            if fr > 0.00005:
                data["signal"] = "BEARISH"
            elif fr < -0.00005:
                data["signal"] = "BULLISH"
            else:
                data["signal"] = "NEUTRAL"
            
    except Exception as e:
        print(f"Error fetching {display_symbol}: {e}")
    return data

def main():
    results = {
        "lastUpdated": datetime.utcnow().isoformat() + "Z",
        "symbols": {}
    }
    
    for item in SYMBOLS:
        results["symbols"][item["display"]] = fetch_data(item["okx"], item["display"])
    
    with open("data.json", "w") as f:
        json.dump(results, f, indent=2)
    
    print("Scan complete.")

if __name__ == "__main__":
    main()
