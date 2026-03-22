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

def main():
    try:
        with open('places.json', 'r', encoding='utf-8') as f:
            places = json.load(f)
    except FileNotFoundError:
        print("places.json not found.")
        return

    updated = False
    for city, spots in places.items():
        for spot in spots:
            photos = spot.get('photos', [])
            if len(photos) < 3:
                print(f"Fetching images for {spot['name']} in {city}...")
                query = f"{spot['name']} {city}"
                images = get_wikimedia_images(query, limit=3)
                if len(images) < 3:
                    images.extend(get_wikimedia_images(spot['name'], limit=3 - len(images)))

                # Deduplicate and keep original if available
                unique_images = []
                # You might want to keep the original photo if it's there
                for p in photos:
                    if p not in unique_images:
                        unique_images.append(p)
                        
                for img in images:
                    if img not in unique_images:
                        unique_images.append(img)
                    if len(unique_images) == 3:
                        break
                
                if unique_images:
                    spot['photos'] = unique_images
                    updated = True
                time.sleep(0.5)

    if updated:
        with open('places.json', 'w', encoding='utf-8') as f:
            json.dump(places, f, indent=2, ensure_ascii=False)
        print("Finished updating images!")
    else:
        print("No images needed updating.")

if __name__ == "__main__":
    main()
