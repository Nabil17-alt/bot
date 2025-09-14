import requests

url = "http://192.168.100.245:8080/"
data = {
    "ticker": "XAUUSD",
    "signal": "BUY",
    "entry": "2340.00",
    "sl": "2325.00",
    "tp1": "2350.00",
    "tp2": "2360.00",
    "tp3": "2370.00"
}

response = requests.post(url, json=data)
print("Status:", response.status_code)
print("Response:", response.text)
