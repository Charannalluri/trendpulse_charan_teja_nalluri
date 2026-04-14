import requests
import time
import json


BASE_URL = "https://hacker-news.firebaseio.com/v0"

def get_top_story_ids():
    url = f"{BASE_URL}/topstories.json"
    response = requests.get(url)
    response.raise_for_status()
    return response.json()[:500] # Limit to 500

def get_item(item_id):
    url = f"{BASE_URL}/item/{item_id}.json"
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()
    return None

def fetch_top_stories():
    story_ids = get_top_story_ids()
    stories = []

    for i, sid in enumerate(story_ids):
        data = get_item(sid)
        if data:
            stories.append({
                "id": data.get("id"),
                "title": data.get("title"),
                "by": data.get("by"),
                "score": data.get("score"),
                "url": data.get("url"),
                "time": data.get("time"),
                "comments": data.get("descendants")
            })

        print(f"Fetched{i+1}/{len(story_ids)}")

    return stories

stories = fetch_top_stories()

# save ti JSON file
with open("hackernews.json","w") as f:
    json.dump(stories, f, indent=4)

print(" JSON file created successfully!")