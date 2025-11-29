import requests
import csv

API_URL = "https://app.rakuten.co.jp/services/api/BooksBook/Search/20170404"
API_KEY = "YOUR_API_KEY"

params = {"applicationId": API_KEY, "booksGenreId": "001001", "page": 1, "hits": 10}

r = requests.get(API_URL, params=params)
data = r.json()

with open("test_isbn.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["isbn"])
    for item in data.get("Items", []):
        isbn = item["Item"]["isbn"]
        writer.writerow([isbn])

print("OK")
