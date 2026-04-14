import requests
import time
import json
import os
from datetime import datetime

BASE_URL = "https://hacker-news.firebaseio.com/v0"
HEADERS = {"User-Agent": "TrendPulse/1.0"}

# Category keywords
categories = {
    "technology": ["ai", "software", "tech", "code", "computer", "data", "cloud", "api", "gpu", "llm"],
    "worldnews": ["war", "government", "country", "president", "election", "climate", "attack", "global"],
    "sports": ["nfl", "nba", "fifa", "sport", "game", "team", "player", "league", "championship"],
    "science": ["research", "study", "space", "physics", "biology", "discovery", "nasa", "genome"],
    "entertainment": ["movie", "film", "music", "netflix", "game", "book", "show", "award", "streaming"]
}

def get_category(title):
    title = title.lower()
    for category, keywords in categories.items():
        for word in keywords:
            if word in title:
                return category
    return None

def fetch_data():
    # Get top story IDs
    url = f"{BASE_URL}/topstories.json"
    ids = requests.get(url, headers=HEADERS).json()[:500]

    results = []
    category_count = {cat: 0 for cat in categories}

    for cat in categories:
        print(f"Processing category: {cat}")

        for sid in ids:
            if category_count[cat] >= 25:
                break

            try:
                item_url = f"{BASE_URL}/item/{sid}.json"
                res = requests.get(item_url, headers=HEADERS)

                if res.status_code != 200:
                    print(f"Failed ID {sid}")
                    continue

                data = res.json()
                if not data or "title" not in data:
                    continue

                story_cat = get_category(data["title"])

                if story_cat == cat:
                    results.append({
                        "post_id": data.get("id"),
                        "title": data.get("title"),
                        "category": cat,
                        "score": data.get("score", 0),
                        "num_comments": data.get("descendants", 0),
                        "author": data.get("by"),
                        "collected_at": datetime.now().isoformat()
                    })

                    category_count[cat] += 1

            except Exception as e:
                print(f"Error fetching {sid}: {e}")

        time.sleep(2)  # per category

    return results

if __name__ == "__main__":
    os.makedirs("data", exist_ok=True)

    stories = fetch_data()

    filename = f"data/trends_{datetime.now().strftime('%Y%m%d')}.json"

    with open(filename, "w") as f:
        json.dump(stories, f, indent=4)

    print(f"✅ Collected {len(stories)} stories. Saved to {filename}")