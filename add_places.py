import json
import os

places_file = 'places.json'

new_places = {
    "Warangal": [
        {
            "name": "Ramappa Temple",
            "type": "Historical",
            "map": "https://maps.google.com/?q=Ramappa+Temple",
            "description": "A UNESCO World Heritage site known for its intricate carvings and floating bricks.",
            "duration_hours": 2,
            "lat": 18.2592,
            "lng": 79.9431,
            "best_time": "October to March",
            "timing": "06:00 AM - 06:00 PM",
            "entry_fee": "Free",
            "photos": [
                "https://upload.wikimedia.org/wikipedia/commons/thumb/c/cb/Ramappa_Temple_2.jpg/960px-Ramappa_Temple_2.jpg"
            ]
        },
        {
            "name": "Laknavaram Lake",
            "type": "Nature",
            "map": "https://maps.google.com/?q=Laknavaram+Lake",
            "description": "A stunning lake surrounded by green hills, famous for its yellow suspension bridge.",
            "duration_hours": 3,
            "lat": 18.1633,
            "lng": 79.9922,
            "best_time": "October to March",
            "timing": "08:00 AM - 05:30 PM",
            "entry_fee": "₹10 per person",
            "photos": [
                "https://upload.wikimedia.org/wikipedia/commons/thumb/7/77/Laknavaram_bridge_View.jpg/960px-Laknavaram_bridge_View.jpg"
            ]
        }
    ],
    "Goa": [
        {
            "name": "Chapora Fort",
            "type": "Historical",
            "map": "https://maps.google.com/?q=Chapora+Fort",
            "description": "Famous from the movie 'Dil Chahta Hai', offering beautiful views of Vagator Beach.",
            "duration_hours": 1.5,
            "lat": 15.6059,
            "lng": 73.7371,
            "best_time": "Late afternoon",
            "timing": "09:30 AM - 05:30 PM",
            "entry_fee": "Free",
            "photos": [
                "https://upload.wikimedia.org/wikipedia/commons/thumb/5/5a/Chapora_Fort.jpg/960px-Chapora_Fort.jpg"
            ]
        },
        {
            "name": "Palolem Beach",
            "type": "Beach",
            "map": "https://maps.google.com/?q=Palolem+Beach",
            "description": "A crescent-shaped beach known for its calm waters and silent noise parties.",
            "duration_hours": 3,
            "lat": 15.0100,
            "lng": 74.0232,
            "best_time": "November to February",
            "timing": "Anytime",
            "entry_fee": "Free",
            "photos": [
                "https://upload.wikimedia.org/wikipedia/commons/thumb/f/f6/Palolem_Beach.jpg/960px-Palolem_Beach.jpg"
            ]
        }
    ],
    "Mumbai": [
        {
            "name": "Haji Ali Dargah",
            "type": "Temple",
            "map": "https://maps.google.com/?q=Haji+Ali+Dargah",
            "description": "A mosque and dargah located on an islet off the coast of Worli in Mumbai.",
            "duration_hours": 1.5,
            "lat": 18.9827,
            "lng": 72.8089,
            "best_time": "Evening",
            "timing": "05:30 AM - 10:00 PM",
            "entry_fee": "Free",
            "photos": [
                "https://upload.wikimedia.org/wikipedia/commons/thumb/d/d7/Haji_Ali_Dargah%2C_Mumbai.jpg/960px-Haji_Ali_Dargah%2C_Mumbai.jpg"
            ]
        },
        {
            "name": "Sanjay Gandhi National Park",
            "type": "Nature",
            "map": "https://maps.google.com/?q=Sanjay+Gandhi+National+Park",
            "description": "A large protected area in the northern part of Mumbai city.",
            "duration_hours": 4,
            "lat": 19.2147,
            "lng": 72.9106,
            "best_time": "Morning",
            "timing": "07:30 AM - 05:30 PM",
            "entry_fee": "₹64 per adult",
            "photos": [
                "https://upload.wikimedia.org/wikipedia/commons/thumb/3/36/Kanheri_Caves%2C_Sanjay_Gandhi_National_Park.jpg/960px-Kanheri_Caves%2C_Sanjay_Gandhi_National_Park.jpg"
            ]
        }
    ],
    "Delhi": [
        {
            "name": "Humayun's Tomb",
            "type": "Historical",
            "map": "https://maps.google.com/?q=Humayun's+Tomb",
            "description": "A UNESCO World Heritage site and the first garden-tomb on the Indian subcontinent.",
            "duration_hours": 2,
            "lat": 28.5933,
            "lng": 77.2507,
            "best_time": "Late afternoon",
            "timing": "06:00 AM - 06:00 PM",
            "entry_fee": "₹35 (Indians)",
            "photos": [
                "https://upload.wikimedia.org/wikipedia/commons/thumb/4/41/Humayun%27s_Tomb_Delhi.jpg/960px-Humayun%27s_Tomb_Delhi.jpg"
            ]
        },
        {
            "name": "Akshardham Temple",
            "type": "Temple",
            "map": "https://maps.google.com/?q=Akshardham+Temple",
            "description": "A massive Hindu temple complex displaying millennia of traditional culture.",
            "duration_hours": 4,
            "lat": 28.6127,
            "lng": 77.2773,
            "best_time": "Evening for light show",
            "timing": "09:30 AM - 08:00 PM",
            "entry_fee": "Free",
            "photos": [
                "https://upload.wikimedia.org/wikipedia/commons/thumb/3/36/Akshardham_Temple%2C_Delhi_India.jpg/960px-Akshardham_Temple%2C_Delhi_India.jpg"
            ]
        }
    ],
    "Pondicherry": [
        {
            "name": "Serenity Beach",
            "type": "Beach",
            "map": "https://maps.google.com/?q=Serenity+Beach",
            "description": "A peaceful beach perfect for surfing and enjoying the breeze.",
            "duration_hours": 2.5,
            "lat": 11.9701,
            "lng": 79.8453,
            "best_time": "Morning",
            "timing": "Anytime",
            "entry_fee": "Free",
            "photos": [
                "https://upload.wikimedia.org/wikipedia/commons/thumb/a/ae/Serenity_Beach_Pondy.jpeg/960px-Serenity_Beach_Pondy.jpeg"
            ]
        },
        {
            "name": "Botanical Garden",
            "type": "Nature",
            "map": "https://maps.google.com/?q=Botanical+Garden+Pondicherry",
            "description": "Historical garden established by French colonists with exotic plant species.",
            "duration_hours": 1.5,
            "lat": 11.9268,
            "lng": 79.8228,
            "best_time": "Afternoon",
            "timing": "10:00 AM - 05:00 PM",
            "entry_fee": "₹20 per person",
            "photos": [
                "https://upload.wikimedia.org/wikipedia/commons/thumb/9/91/Pondicherry_Botanical_Garden.jpg/960px-Pondicherry_Botanical_Garden.jpg"
            ]
        }
    ],
    "Jaipur": [
        {
            "name": "Nahargarh Fort",
            "type": "Historical",
            "map": "https://maps.google.com/?q=Nahargarh+Fort",
            "description": "A fort that stands on the edge of the Aravalli Hills overlooking the city.",
            "duration_hours": 2,
            "lat": 26.9373,
            "lng": 75.8155,
            "best_time": "Sunset",
            "timing": "10:00 AM - 05:30 PM",
            "entry_fee": "₹50 (Indians)",
            "photos": [
                "https://upload.wikimedia.org/wikipedia/commons/thumb/9/93/Nahargarh_Fort_Jaipur.jpg/960px-Nahargarh_Fort_Jaipur.jpg"
            ]
        },
        {
            "name": "Jal Mahal",
            "type": "Historical",
            "map": "https://maps.google.com/?q=Jal+Mahal",
            "description": "A beautiful palace situated in the middle of the Man Sagar Lake.",
            "duration_hours": 1,
            "lat": 26.9535,
            "lng": 75.8459,
            "best_time": "Evening",
            "timing": "View from outside anytime",
            "entry_fee": "Free",
            "photos": [
                "https://upload.wikimedia.org/wikipedia/commons/thumb/9/99/Jal_Mahal_Jaipur.jpg/960px-Jal_Mahal_Jaipur.jpg"
            ]
        }
    ],
    "Manali": [
        {
            "name": "Jogini Waterfall",
            "type": "Nature",
            "map": "https://maps.google.com/?q=Jogini+Waterfall",
            "description": "A beautiful cascading waterfall accessible via a short scenic trek from Vashisht.",
            "duration_hours": 3,
            "lat": 32.2743,
            "lng": 77.1856,
            "best_time": "Morning",
            "timing": "Sunrise to Sunset",
            "entry_fee": "Free",
            "photos": [
                "https://upload.wikimedia.org/wikipedia/commons/thumb/f/f8/Jogini_Falls.jpg/960px-Jogini_Falls.jpg"
            ]
        },
        {
            "name": "Manu Temple",
            "type": "Temple",
            "map": "https://maps.google.com/?q=Manu+Temple",
            "description": "An ancient temple dedicated to Sage Manu, located in Old Manali.",
            "duration_hours": 1.5,
            "lat": 32.2530,
            "lng": 77.1750,
            "best_time": "Afternoon",
            "timing": "06:00 AM - 05:00 PM",
            "entry_fee": "Free",
            "photos": [
                "https://upload.wikimedia.org/wikipedia/commons/thumb/1/12/Manu_Temple_Manali.jpg/960px-Manu_Temple_Manali.jpg"
            ]
        }
    ],
    "Bali": [
        {
            "name": "Tanah Lot",
            "type": "Temple",
            "map": "https://maps.google.com/?q=Tanah+Lot",
            "description": "A rock formation home to the ancient Hindu pilgrimage temple Pura Tanah Lot.",
            "duration_hours": 2,
            "lat": -8.6212,
            "lng": 115.0868,
            "best_time": "Sunset",
            "timing": "07:00 AM - 07:00 PM",
            "entry_fee": "IDR 60,000",
            "photos": [
                "https://upload.wikimedia.org/wikipedia/commons/thumb/2/29/Tanah_Lot_Temple_Bali.jpg/960px-Tanah_Lot_Temple_Bali.jpg"
            ]
        },
        {
            "name": "Mount Batur",
            "type": "Nature",
            "map": "https://maps.google.com/?q=Mount+Batur",
            "description": "An active volcano known for its popular sunrise trek.",
            "duration_hours": 5,
            "lat": -8.2413,
            "lng": 115.3773,
            "best_time": "Early Morning Trek",
            "timing": "24 hours",
            "entry_fee": "Varies by guide",
            "photos": [
                "https://upload.wikimedia.org/wikipedia/commons/thumb/5/5f/Mount_Batur_Sunrise.jpg/960px-Mount_Batur_Sunrise.jpg"
            ]
        }
    ]
}

def enrich():
    with open(places_file, 'r', encoding='utf-8') as f:
        places_data = json.load(f)
        
    for city, places in new_places.items():
        if city in places_data:
            existing_names = [p['name'] for p in places_data[city]]
            for new_place in places:
                if new_place['name'] not in existing_names:
                    places_data[city].append(new_place)
                    
    with open(places_file, 'w', encoding='utf-8') as f:
        json.dump(places_data, f, indent=2, ensure_ascii=False)
        
if __name__ == "__main__":
    enrich()
    print("Enriched places successfully!")
