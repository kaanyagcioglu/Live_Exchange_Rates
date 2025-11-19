import requests
from datetime import datetime

print("Anlık Döviz Kurları (1 Birim = x TRY)")
print(f"Son Güncelleme: {datetime.now().strftime('%H:%M:%S')}")
print("-" * 35)

url = "https://api.exchangerate-api.com/v4/latest/TRY"
try:
    data = requests.get(url, timeout=5).json()
    rates = data['rates']
    print(f"USD: {1/rates['USD']:.4f}")
    print(f"EUR: {1/rates['EUR']:.4f}")
    print(f"GBP: {1/rates['GBP']:.4f}")
    print(f"CHF: {1/rates['CHF']:.4f}")
    print(f"JPY: {1/rates['JPY']:.2f}")
    print("\nKaynak: exchangerate-api.com (ücretsiz)")
except:
    print("Veri çekilemedi, interneti kontrol et.")
