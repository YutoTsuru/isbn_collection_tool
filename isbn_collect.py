import requests
import csv
import time

API_URL = "https://app.rakuten.co.jp/services/api/BooksBook/Search/20170404"
API_KEY = "YOUR_API_KEY"

GENRES = [
    "001001", "001002", "001003", "001004", "001005",
    "001006", "001007", "001008", "001009", "001010"
]

OUTPUT = "isbn_list.csv"
ISBN_SET = set()

with open(OUTPUT, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["isbn"])

    for genre in GENRES:
        for page in range(1, 101):
            params = {
                "applicationId": API_KEY,
                "booksGenreId": genre,
                "page": page,
                "hits": 30
            }

            r = requests.get(API_URL, params=params)
            data = r.json()

            if "Items" not in data:
                break

            for item in data["Items"]:
                isbn = item["Item"]["isbn"]
                if isbn not in ISBN_SET:
                    ISBN_SET.add(isbn)
                    writer.writerow([isbn])

            time.sleep(0.2)

print("DONE")
