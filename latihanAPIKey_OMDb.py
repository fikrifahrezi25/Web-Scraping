import requests
import pandas as pd

API_KEY = "2ec66198"
imdb_id = "tt3896198"

url = (
    f"https://www.omdbapi.com/?"
    f"i={imdb_id}&apikey={API_KEY}"
)

response = requests.get(url)
response.status_code
data = response.json()
data

type(data)

data["Title"]

data["Ratings"]

data["Runtime"]

durasi_menit = int(data["Runtime"].replace(" min", ""))
durasi_menit

data["imdbRating"]

data["imdbVotes"]

data["BoxOffice"]

judul_film = data["Title"]
tahun = int(data["Year"])
genre = data["Genre"]
sutradara = data["Director"]
durasi_menit = int(data["Runtime"].replace(" min", ""))
rating_imdb = float(data["imdbRating"])
jumlah_vote = int(data["imdbVotes"].replace(",", ""))
box_office_usd = int(data["BoxOffice"].replace("$", "").replace(",", ""))

print("Judul Film :", judul_film)
print("Tahun Rilis :", tahun)
print("Genre :", genre)
print("Sutradara :", sutradara)
print("Durasi (menit) :", durasi_menit)
print("Rating IMDb :", rating_imdb)
print("Jumlah Vote :", jumlah_vote)
print("Box Office (USD) :", box_office_usd)

movie_df = pd.DataFrame({
    "Judul": [judul_film],
    "Tahun": [tahun],
    "Genre": [genre],
    "Sutradara": [sutradara],
    "Durasi_Menit": [durasi_menit],
    "Rating_IMDb": [rating_imdb],
    "Jumlah_Vote": [jumlah_vote],
    "Box_Office_USD": [box_office_usd]
})

movie_df

movie_df.to_csv(
    "film_omdb.csv",
    index=False,
    encoding="utf-8-sig"
)

print("File berhasil disimpan")
