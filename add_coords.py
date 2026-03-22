import json
import hashlib
import os

# Use the script's directory as the base path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

city_centers = {
    "Warangal": [17.9689, 79.5941],
    "Goa": [15.2993, 74.1240],
    "Mumbai": [19.0760, 72.8777],
    "Delhi": [28.6139, 77.2090],
    "Pondicherry": [11.9416, 79.8083]
}

def get_offset(name):
    # deterministic random between -0.05 and 0.05
    h = int(hashlib.md5(name.encode('utf-8')).hexdigest(), 16)
    r1 = ((h % 100) / 100.0) * 0.1 - 0.05
    r2 = (((h // 100) % 100) / 100.0) * 0.1 - 0.05
    return r1, r2

# places
places_path = os.path.join(BASE_DIR, 'places.json')
with open(places_path, 'r', encoding='utf-8') as f:
    places = json.load(f)
for c, pts in places.items():
    if c in city_centers:
        for p in pts:
            r1, r2 = get_offset(p['name'])
            p['lat'] = round(float(city_centers[c][0] + r1), 4)  # type: ignore
            p['lng'] = round(float(city_centers[c][1] + r2), 4)  # type: ignore
with open(places_path, 'w', encoding='utf-8') as f:
    json.dump(places, f, indent=2)

# food
food_path = os.path.join(BASE_DIR, 'food.json')
with open(food_path, 'r', encoding='utf-8') as f:
    food = json.load(f)
for c, cat in food.items():
    if c in city_centers:
        for kind, pts in cat.items():
            for p in pts:
                r1, r2 = get_offset(p['name'])
                p['lat'] = round(float(city_centers[c][0] + r1), 4)  # type: ignore
                p['lng'] = round(float(city_centers[c][1] + r2), 4)  # type: ignore
with open(food_path, 'w', encoding='utf-8') as f:
    json.dump(food, f, indent=2)

print("Coordinates updated successfully!")
