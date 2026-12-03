import requests
import pandas as pd

url = "https://api.kemnaker.go.id/karirhub/onboarding/v2/provinces"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept": "application/json, text/plain, */*",
    "Referer": "https://karirhub.kemnaker.go.id/",
    "Origin": "https://karirhub.kemnaker.go.id"
}

response = requests.get(url)
print("Status Code:", response.status_code)

data = response.json()
print(data)

rows = data["data"]
df = pd.DataFrame(rows)
df.head()

df.to_excel("data_provinsi_kemnaker.xlsx", sheet_name="Provinsi", index=False)
print("Data berhasil disimpan ke data_provinsi_kemnaker.xlsx")

# Opsional: Menyimpan informasi metadata (meta) dari JSON ke sheet/file terpisah
meta_df = pd.DataFrame([data["meta"]])
meta_df.to_excel("meta_provinsi_kemnaker.xlsx", sheet_name="Meta", index=False)
meta_df
