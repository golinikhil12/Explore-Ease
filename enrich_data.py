import json
import random

# Read existing places
places = {}
try:
    with open('places.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
        if isinstance(data, dict):
            places.update(data)
except FileNotFoundError:
    pass

# Augment places with new info
mock_images = [
    "https://images.unsplash.com/photo-1590050752117-238cb0fb12b1?w=400&h=300&fit=crop",
    "https://images.unsplash.com/photo-1548013146-72479768bada?w=400&h=300&fit=crop",
    "https://images.unsplash.com/photo-1564507592333-c60657eea523?w=400&h=300&fit=crop",
    "https://images.unsplash.com/photo-1512343879784-a960bf40e7f2?w=400&h=300&fit=crop",
    "https://images.unsplash.com/photo-1524492412937-b28074a5d7da?w=400&h=300&fit=crop",
    "https://images.unsplash.com/photo-1582510003544-4d00b7f74220?w=400&h=300&fit=crop",
    "https://images.unsplash.com/photo-1605640840469-80fbcdba7179?w=400&h=300&fit=crop",
    "https://images.unsplash.com/photo-1623833758145-81216d7a5528?w=400&h=300&fit=crop"
]

for city, spots in places.items():
    for spot in spots:
        if 'best_time' not in spot:
            spot['best_time'] = "October to March"
        if 'timing' not in spot:
            spot['timing'] = "09:00 AM - 06:00 PM"
        if 'entry_fee' not in spot:
            spot['entry_fee'] = random.choice(["Free", "₹50 per person", "₹100 per person", "₹20 (Indians) / ₹500 (Foreigners)"])
        if 'photos' not in spot:
            spot['photos'] = random.sample(mock_images, 3)

with open('places.json', 'w', encoding='utf-8') as f:
    json.dump(places, f, indent=2)

# Create city_info.json
city_info = {
    "Warangal": {
        "local_foods": ["Sarva Pindi", "Orugallu Gudalu", "Karijelu", "Gongura Pachadi"],
        "travel_tips": [
            "Carry an umbrella during summer as temperatures can soar.",
            "Hire a local guide to fully understand the Kakatiya history.",
            "Best traveled via auto-rickshaws within the city."
        ]
    },
    "Goa": {
        "local_foods": ["Goan Fish Curry", "Pork Vindaloo", "Bebinca", "Feni"],
        "travel_tips": [
            "Rent a scooter for the cheapest and best way to explore.",
            "Always respect local beach rules and avoid entering the water at night.",
            "Carry sunscreen and stay hydrated."
        ]
    },
    "Mumbai": {
        "local_foods": ["Vada Pav", "Pav Bhaji", "Misal Pav", "Bombay Sandwich"],
        "travel_tips": [
            "Use the Mumbai local trains but avoid peak hours (7-10 AM, 5-8 PM).",
            "Keep belongings safe in crowded markets.",
            "Always carry some cash for street food."
        ]
    },
    "Delhi": {
        "local_foods": ["Chole Bhature", "Aloo Tikki", "Butter Chicken", "Parathas in paranthe wali gali"],
        "travel_tips": [
            "The Delhi Metro is the safest and fastest way to get around.",
            "Bargain hard when shopping in local markets like Chandni Chowk.",
            "Air quality can be poor in winter, carry a mask."
        ]
    },
    "Pondicherry": {
        "local_foods": ["Croissants", "Crepes", "South Indian Seafood", "Bouillabaisse"],
        "travel_tips": [
            "Rent a bicycle to explore the French Quarter slowly.",
            "Visit Auroville early in the morning.",
            "Respect the silence policy near the Sri Aurobindo Ashram."
        ]
    }
}

with open('city_info.json', 'w', encoding='utf-8') as f:
    json.dump(city_info, f, indent=2)
