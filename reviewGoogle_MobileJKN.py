# pip install google_play_scraper
from google_play_scraper import app, reviews
import pandas as pd

app_id = "app.bpjs.mobile"

info = app(
    app_id,
    lang='id',
    country='id'
)

info["title"]

info

info["score"]

info["installs"]

info["genre"]

info["developer"]

info["released"]

hasil_review, token = reviews(
    app_id,
    lang='id',
    country='id',
    count=100
)

len(hasil_review)

hasil_review[0]

hasil_review[0]["userName"]

hasil_review[0]["score"]

hasil_review[0]["content"]

hasil_review[0]["at"]

hasil_review[0]["thumbsUpCount"]

df_review = pd.DataFrame(hasil_review)

df_review.head()

df_review_bersih = df_review[
    [
        "userName",
        "score",
        "content",
        "at",
        "thumbsUpCount"
    ]
]

df_review_bersih.head()

len(df_review_bersih)

df_review_bersih.to_csv(
    "review_mobile_jkn.csv",
    index=False,
    encoding="utf-8-sig"
)
