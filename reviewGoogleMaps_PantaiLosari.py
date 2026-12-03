from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install())
)

url = "https://www.google.com/maps/place/?q=place_id:ChIJidAw6lIdvy0RkBC2CayiAWE"

driver.get(url)

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import pandas as pd
import time

time.sleep(10)

driver.title

buttons = driver.find_elements(By.TAG_NAME, "button")

len(buttons)

for i, button in enumerate(buttons):
    if button.text != "":
        print(i, ":", button.text)

# Klik tab/tombol Ulasan secara dinamis berdasarkan teks
for button in buttons:
    if "Ulasan" in button.text or "Reviews" in button.text:
        button.click()
        break

time.sleep(5)

spans = driver.find_elements(By.TAG_NAME, "span")

len(spans)

review_texts = []

spans = driver.find_elements(By.TAG_NAME, "span")

for span in spans:
    text = span.text
    if len(text) > 30:
        review_texts.append(text)

len(review_texts)

for i, review in enumerate(review_texts[:10]):
    print("Review", i+1)
    print(review)
    print("-"*50)

reviews = driver.find_elements(By.XPATH, '//div[@data-review-id]')
len(reviews)

# Scroll panel ulasan menggunakan ancestor dari elemen review pertama
if len(reviews) > 0:
    scrollable_div = reviews[0].find_element(By.XPATH, "./ancestor::div[4]")
    for i in range(10):  # bisa dinaikkan sesuai kebutuhan
        driver.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight", scrollable_div)
        time.sleep(2)
else:
    print("Belum ada elemen review yang terdeteksi.")

reviews = driver.find_elements(By.XPATH, '//div[@data-review-id]')
len(reviews)

import pandas as pd

data = []

for r in reviews:
    teks = r.text.split("\n")

    if len(teks) >= 3:
        data.append({
            "user": teks[0],
            "rating": teks[1],
            "waktu": teks[2],
            "review": " ".join(teks[3:])
        })

df = pd.DataFrame(data)
df.head()

df.to_csv("review_pantai_losari.csv", index=False, encoding="utf-8-sig")
print("File berhasil disimpan")
