import os
import json
import time
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("NEWSAPI_KEY")

QUERIES = [
    '"Indian startup" AND funding',
    '"Indian startup" AND layoffs',
    'India AND fintech AND funding',
    'India AND startup AND "Series A"',
    'India AND startup AND acquisition',
]

all_articles = []
seen_urls = set()

for query in QUERIES:
    url = "https://newsapi.org/v2/everything"
    params = {
        "q": query,
        "language": "en",
        "sortBy": "publishedAt",
        "pageSize": 20,
        "apiKey": API_KEY
    }
    response = requests.get(url, params=params, timeout=15)
    data = response.json()

    if data.get("status") != "ok":
        print(f"Query failed: {query} -> {data}")
        continue

    new_count = 0
    for article in data["articles"]:
        if article["url"] not in seen_urls:
            seen_urls.add(article["url"])
            all_articles.append(article)
            new_count += 1

    print(f"Query '{query}': {new_count} new articles (total so far: {len(all_articles)})")
    time.sleep(1)

os.makedirs("data/raw", exist_ok=True)
with open("data/raw/articles.json", "w", encoding="utf-8") as f:
    json.dump(all_articles, f, ensure_ascii=False, indent=2)

print(f"\nTotal unique articles collected: {len(all_articles)}")