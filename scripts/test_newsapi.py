import os
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("NEWSAPI_KEY")

url = "https://newsapi.org/v2/everything"
params = {
    "q": "Indian startup funding",
    "language": "en",
    "sortBy": "publishedAt",
    "pageSize": 10,
    "apiKey": API_KEY
}

response = requests.get(url, params=params, timeout=15)
print("Status code:", response.status_code)
data = response.json()

if data.get("status") == "ok":
    print(f"Total results available: {data['totalResults']}")
    for article in data["articles"][:5]:
        print(f"\n- {article['title']}")
        print(f"  Source: {article['source']['name']} | Published: {article['publishedAt']}")
else:
    print(data)