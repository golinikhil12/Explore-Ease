import json
import time

import requests

def get_wikimedia_images(query, limit=3):
    url = "https://commons.wikimedia.org/w/api.php"
    params = {
        "action": "query",
        "generator": "search",
        "gsrsearch": f"filetype:bitmap {query}",
        "gsrnamespace": 6,
        "gsrlimit": limit,
        "prop": "imageinfo",
        "iiprop": "url",
        "iiurlwidth": 600,
        "format": "json"
    }
    try:
        headers = {'User-Agent': 'ExploreEaseAgent/1.0'}
        res = requests.get(url, params=params, headers=headers, timeout=10)
        data = res.json()
        pages = data.get("query", {}).get("pages", {})
        urls = []
        for page_id, page_info in pages.items():
            if "imageinfo" in page_info:
                info = page_info["imageinfo"][0]
                urls.append(info.get("thumburl", info["url"]))
        return urls
    except Exception as e:
        print(f"Error for {query}: {e}")
        return []

from typing import Dict, List, Any

with open('places.json', 'r', encoding='utf-8') as f:
    places: Dict[str, List[Dict[str, Any]]] = json.load(f)

for city, spots in places.items():
    for spot in spots:
        print(f"Fetching images for {spot['name']} in {city}...")
        query = f"{spot['name']} {city}"
        images = get_wikimedia_images(query, limit=3)
        if len(images) < 3:
            images.extend(get_wikimedia_images(spot['name'], limit=3 - len(images)))

        # Deduplicate
        unique_images = []
        for img in images:
            if img not in unique_images:
                unique_images.append(img)
            if len(unique_images) == 3:
                break

        # If we couldn't find anything, we leave the existing mock photos
        # so it's not empty
        if unique_images:
            spot['photos'] = unique_images
        time.sleep(0.5)

with open('places.json', 'w', encoding='utf-8') as f:
    json.dump(places, f, indent=2)

print("Finished updating images!")
