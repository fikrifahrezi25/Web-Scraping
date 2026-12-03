import requests
from bs4 import BeautifulSoup
import pandas as pd

# Target URL
url = "https://www.hostinger.com/id/domain"

# User-agent
headers = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML,"
        " like Gecko) Chrome/122.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "id-ID,id;q=0.9,en-US;q=0.8,en;q=0.7",
}

response = requests.get(url, headers=headers)
print(f"Status Code: {response.status_code}")

data_domain = []
if response.status_code == 200:
    soup = BeautifulSoup(response.text, "html.parser")
    rows = soup.find_all("tr")
    
    for row in rows:
        cols = row.find_all("td")
        if len(cols) >= 3:
            try:
                nama_tld = cols[0].text.strip()
                harga = cols[2].text.strip()
                data_domain.append({"Ekstensi Domain": nama_tld, "Harga": harga})
            except Exception as e:
                continue
                
    print(f"Berhasil mengekstrak {len(data_domain)} data domain!")
else:
    print(f"Gagal mengakses website, status code: {response.status_code}")

if data_domain:
    df = pd.DataFrame(data_domain)
    print("--- 10 Data Teratas (Mentah) ---")
    print(df.head(10))
    
    # Pembersihan angka untuk visualisasi (misal 'Rp34.900' -> 34900)
    df['Harga_Angka'] = df['Harga'].str.replace(r'[^0-9]', '', regex=True)
    df['Harga_Angka'] = pd.to_numeric(df['Harga_Angka'], errors='coerce')
    df_clean = df.dropna(subset=['Harga_Angka']).copy()
    
    # Simpan ke CSV
    df_clean[['Ekstensi Domain', 'Harga']].to_csv("domain_hostinger.csv", index=False)
    print("\nData berhasil disimpan ke 'domain_hostinger.csv'!")
else:
    print("Data kosong.")
