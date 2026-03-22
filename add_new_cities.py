import json

new_places = {
    "Agra": [
        {
            "name": "Taj Mahal", "type": "Historical", "map": "https://maps.google.com/?q=Taj+Mahal",
            "description": "An ivory-white marble mausoleum on the right bank of the river Yamuna.",
            "duration_hours": 3, "lat": 27.1751, "lng": 78.0421, "best_time": "Sunrise", "timing": "06:00 AM - 06:30 PM", "entry_fee": "₹50 (Indians) / ₹1100 (Foreigners)",
            "photos": ["https://upload.wikimedia.org/wikipedia/commons/thumb/1/1d/Taj_Mahal_%28Edited%29.jpeg/960px-Taj_Mahal_%28Edited%29.jpeg"]
        },
        {
            "name": "Agra Fort", "type": "Historical", "map": "https://maps.google.com/?q=Agra+Fort",
            "description": "A historical fort and former residence of the emperors of the Mughal Dynasty.",
            "duration_hours": 2, "lat": 27.1795, "lng": 78.0211, "best_time": "Morning", "timing": "06:00 AM - 06:00 PM", "entry_fee": "₹50 (Indians) / ₹650 (Foreigners)",
            "photos": ["https://upload.wikimedia.org/wikipedia/commons/thumb/c/ca/Agra_Fort%2C_Diwan-i-Am.jpg/960px-Agra_Fort%2C_Diwan-i-Am.jpg"]
        }
    ],
    "Udaipur": [
        {
            "name": "City Palace", "type": "Historical", "map": "https://maps.google.com/?q=City+Palace+Udaipur",
            "description": "A palace complex situated in the city of Udaipur, built over a period of nearly 400 years.",
            "duration_hours": 3, "lat": 24.5764, "lng": 73.6835, "best_time": "Morning", "timing": "09:30 AM - 05:30 PM", "entry_fee": "₹300 Per Person",
            "photos": ["https://upload.wikimedia.org/wikipedia/commons/thumb/2/25/City_Palace%2C_Udaipur_-_Main_Facade_and_Lake_Pichola.jpg/960px-City_Palace%2C_Udaipur_-_Main_Facade_and_Lake_Pichola.jpg"]
        },
        {
            "name": "Lake Pichola", "type": "Nature", "map": "https://maps.google.com/?q=Lake+Pichola",
            "description": "An artificial fresh water lake, created in the year 1362 AD.",
            "duration_hours": 2, "lat": 24.5724, "lng": 73.6784, "best_time": "Sunset", "timing": "09:00 AM - 06:00 PM", "entry_fee": "₹400 for Boat Ride",
            "photos": ["https://upload.wikimedia.org/wikipedia/commons/thumb/b/b5/Jag_Mandir_Palace%2C_Lake_Pichola%2C_Udaipur_-_Aug_2019.jpg/960px-Jag_Mandir_Palace%2C_Lake_Pichola%2C_Udaipur_-_Aug_2019.jpg"]
        }
    ],
    "Varanasi": [
        {
            "name": "Dashashwamedh Ghat", "type": "Temple", "map": "https://maps.google.com/?q=Dashashwamedh+Ghat",
            "description": "The main ghat in Varanasi on the Ganga River, famous for the evening Ganga Aarti.",
            "duration_hours": 2, "lat": 25.3060, "lng": 83.0107, "best_time": "Evening Aarti", "timing": "24 hours", "entry_fee": "Free",
            "photos": ["https://upload.wikimedia.org/wikipedia/commons/thumb/f/f6/Varanasi_Ganga_Aarti_at_Dashashwamedh_Ghat.jpg/960px-Varanasi_Ganga_Aarti_at_Dashashwamedh_Ghat.jpg"]
        },
        {
            "name": "Kashi Vishwanath Temple", "type": "Temple", "map": "https://maps.google.com/?q=Kashi+Vishwanath+Temple",
            "description": "One of the most famous Hindu temples dedicated to Lord Shiva.",
            "duration_hours": 2, "lat": 25.3109, "lng": 83.0107, "best_time": "Early Morning", "timing": "03:00 AM - 11:00 PM", "entry_fee": "Free",
            "photos": ["https://upload.wikimedia.org/wikipedia/commons/thumb/b/bc/Kashi_Vishwanath_Temple_Banaras.jpg/960px-Kashi_Vishwanath_Temple_Banaras.jpg"]
        }
    ],
    "Munnar": [
        {
            "name": "Tea Gardens", "type": "Nature", "map": "https://maps.google.com/?q=Munnar+Tea+Gardens",
            "description": "Rolling hills covered with emerald-green tea plantations.",
            "duration_hours": 3, "lat": 10.0889, "lng": 77.0595, "best_time": "Morning", "timing": "Sunrise to Sunset", "entry_fee": "Free",
            "photos": ["https://upload.wikimedia.org/wikipedia/commons/thumb/0/07/Munnar_Tea_Plantations_Panorama.jpg/960px-Munnar_Tea_Plantations_Panorama.jpg"]
        },
        {
            "name": "Eravikulam National Park", "type": "Nature", "map": "https://maps.google.com/?q=Eravikulam+National+Park",
            "description": "A national park taking you along the Western Ghats, home to the endangered Nilgiri Tahr.",
            "duration_hours": 3, "lat": 10.2018, "lng": 77.0505, "best_time": "Morning", "timing": "07:00 AM - 04:00 PM", "entry_fee": "₹200 (Indians)",
            "photos": ["https://upload.wikimedia.org/wikipedia/commons/thumb/4/4b/Nilgiri_tahr_at_Eravikulam_National_Park.jpg/960px-Nilgiri_tahr_at_Eravikulam_National_Park.jpg"]
        }
    ],
    "Rishikesh": [
        {
            "name": "Lakshman Jhula", "type": "Historical", "map": "https://maps.google.com/?q=Lakshman+Jhula",
            "description": "An iconic suspension bridge across the river Ganges.",
            "duration_hours": 1, "lat": 30.1265, "lng": 78.3243, "best_time": "Evening", "timing": "24 hours", "entry_fee": "Free",
            "photos": ["https://upload.wikimedia.org/wikipedia/commons/thumb/0/00/Lakshman_Jhula_Rishikesh.jpg/960px-Lakshman_Jhula_Rishikesh.jpg"]
        },
        {
            "name": "Triveni Ghat", "type": "Temple", "map": "https://maps.google.com/?q=Triveni+Ghat",
            "description": "The biggest and most prominent ghat in Rishikesh famous for Maha Aarti.",
            "duration_hours": 2, "lat": 30.1064, "lng": 78.2933, "best_time": "Late Afternoon/Evening", "timing": "24 hours", "entry_fee": "Free",
            "photos": ["https://upload.wikimedia.org/wikipedia/commons/thumb/0/07/Ganga_River_View_At_Triveni_Ghat_Rishikesh_14.jpg/960px-Ganga_River_View_At_Triveni_Ghat_Rishikesh_14.jpg"]
        }
    ],
    "Dubai": [
        {
            "name": "Burj Khalifa", "type": "Historical", "map": "https://maps.google.com/?q=Burj+Khalifa",
            "description": "The tallest building in the world with observation decks offering panoramic views.",
            "duration_hours": 2, "lat": 25.1972, "lng": 55.2744, "best_time": "Sunset", "timing": "10:00 AM - 11:00 PM", "entry_fee": "AED 169",
            "photos": ["https://upload.wikimedia.org/wikipedia/commons/thumb/c/c8/Burj_Khalifa_Dubai.jpg/960px-Burj_Khalifa_Dubai.jpg"]
        },
        {
            "name": "The Dubai Mall", "type": "Shopping", "map": "https://maps.google.com/?q=Dubai+Mall",
            "description": "A massive shopping and entertainment complex.",
            "duration_hours": 4, "lat": 25.1985, "lng": 55.2796, "best_time": "Anytime", "timing": "10:00 AM - 12:00 AM", "entry_fee": "Free",
            "photos": ["https://upload.wikimedia.org/wikipedia/commons/thumb/b/ba/Dubai_Mall_interior.jpg/960px-Dubai_Mall_interior.jpg"]
        }
    ],
    "Paris": [
        {
            "name": "Eiffel Tower", "type": "Historical", "map": "https://maps.google.com/?q=Eiffel+Tower",
            "description": "Wrought-iron lattice tower on the Champ de Mars, the symbol of Paris.",
            "duration_hours": 3, "lat": 48.8584, "lng": 2.2945, "best_time": "Sunset/Evening", "timing": "09:30 AM - 11:45 PM", "entry_fee": "€28",
            "photos": ["https://upload.wikimedia.org/wikipedia/commons/thumb/8/85/Tour_Eiffel_Wikimedia_Commons_%28cropped%29.jpg/960px-Tour_Eiffel_Wikimedia_Commons_%28cropped%29.jpg"]
        },
        {
            "name": "Louvre Museum", "type": "Museum", "map": "https://maps.google.com/?q=Louvre+Museum",
            "description": "The world's most-visited museum and a historic monument in Paris.",
            "duration_hours": 4, "lat": 48.8606, "lng": 2.3376, "best_time": "Morning", "timing": "09:00 AM - 06:00 PM", "entry_fee": "€17",
            "photos": ["https://upload.wikimedia.org/wikipedia/commons/thumb/6/66/Louvre_Museum_Wikimedia_Commons.jpg/960px-Louvre_Museum_Wikimedia_Commons.jpg"]
        }
    ],
    "Tokyo": [
        {
            "name": "Senso-ji", "type": "Temple", "map": "https://maps.google.com/?q=Senso-ji",
            "description": "Tokyo's oldest temple, and one of its most significant.",
            "duration_hours": 2, "lat": 35.7148, "lng": 139.7967, "best_time": "Morning", "timing": "06:00 AM - 05:00 PM", "entry_fee": "Free",
            "photos": ["https://upload.wikimedia.org/wikipedia/commons/thumb/f/fa/Sens%C5%8D-ji_Temple_in_Tokyo.jpg/960px-Sens%C5%8D-ji_Temple_in_Tokyo.jpg"]
        },
        {
            "name": "Tokyo Skytree", "type": "Historical", "map": "https://maps.google.com/?q=Tokyo+Skytree",
            "description": "A broadcasting and observation tower offering spectacular city views.",
            "duration_hours": 2, "lat": 35.7101, "lng": 139.8107, "best_time": "Evening", "timing": "10:00 AM - 09:00 PM", "entry_fee": "¥2,100",
            "photos": ["https://upload.wikimedia.org/wikipedia/commons/thumb/9/90/Tokyo_Skytree_2012.JPG/960px-Tokyo_Skytree_2012.JPG"]
        }
    ]
}

new_food = {
    "Agra": {
        "breakfast": [{"name": "Bedai and Jalebi", "lat": 27.1766, "lng": 78.0081}],
        "lunch": [{"name": "Mughlai Cuisine", "lat": 27.1645, "lng": 78.0267}],
        "dinner": [{"name": "Petha & Chaat", "lat": 27.1751, "lng": 78.0421}]
    },
    "Udaipur": {
        "breakfast": [{"name": "Poha & Kachori", "lat": 24.5710, "lng": 73.6895}],
        "lunch": [{"name": "Rajasthani Thali", "lat": 24.5854, "lng": 73.6811}],
        "dinner": [{"name": "Lal Maas", "lat": 24.5926, "lng": 73.6843}]
    },
    "Varanasi": {
        "breakfast": [{"name": "Kachori Sabzi & Jalebi", "lat": 25.3115, "lng": 83.0108}],
        "lunch": [{"name": "Banarasi Thali", "lat": 25.3056, "lng": 82.9982}],
        "dinner": [{"name": "Malaiyyo & Chaat", "lat": 25.3176, "lng": 83.0033}]
    },
    "Munnar": {
        "breakfast": [{"name": "Appam with Stew", "lat": 10.0889, "lng": 77.0595}],
        "lunch": [{"name": "Kerala Meals with Fish Fry", "lat": 10.0911, "lng": 77.0622}],
        "dinner": [{"name": "Malabar Biryani", "lat": 10.0855, "lng": 77.0611}]
    },
    "Rishikesh": {
        "breakfast": [{"name": "Aloo Puri", "lat": 30.1085, "lng": 78.2917}],
        "lunch": [{"name": "Ayurvedic Ayurvedic Thali", "lat": 30.1265, "lng": 78.3243}],
        "dinner": [{"name": "North Indian Vegetarian", "lat": 30.1154, "lng": 78.3031}]
    },
    "Dubai": {
        "breakfast": [{"name": "Balaleet", "lat": 25.2644, "lng": 55.2977}],
        "lunch": [{"name": "Shawarma & Hummus", "lat": 25.1985, "lng": 55.2796}],
        "dinner": [{"name": "Al Machboos", "lat": 25.0657, "lng": 55.1404}]
    },
    "Paris": {
        "breakfast": [{"name": "Croissant & Café au lait", "lat": 48.8566, "lng": 2.3522}],
        "lunch": [{"name": "Baguette Sandwich", "lat": 48.8606, "lng": 2.3376}],
        "dinner": [{"name": "Steak Frites", "lat": 48.8584, "lng": 2.2945}]
    },
    "Tokyo": {
        "breakfast": [{"name": "Onigiri & Miso Soup", "lat": 35.6895, "lng": 139.6917}],
        "lunch": [{"name": "Sushi", "lat": 35.6762, "lng": 139.6503}],
        "dinner": [{"name": "Ramen", "lat": 35.7101, "lng": 139.8107}]
    }
}

new_city_info = {
    "Agra": {
        "local_foods": ["Petha", "Bedai", "Mughlai Chicken"],
        "travel_tips": ["Beware of overly aggressive tour guides near Taj.", "Visit Taj Mahal early at sunrise to beat crowds."],
        "hotels": ["Taj Hotel & Convention Centre", "The Oberoi Amarvilas", "ITC Mughal"],
        "avg_food_cost": 800,
        "avg_transport_cost": 400
    },
    "Udaipur": {
        "local_foods": ["Dal Baati Churma", "Laal Maas", "Mirchi Bada"],
        "travel_tips": ["Book boat rides in advance during season.", "Wear comfortable shoes for palaces."],
        "hotels": ["Taj Lake Palace", "The Leela Palace", "Trident Udaipur"],
        "avg_food_cost": 1200,
        "avg_transport_cost": 500
    },
    "Varanasi": {
        "local_foods": ["Kachori Sabzi", "Malaiyyo", "Banarasi Paan"],
        "travel_tips": ["Respect the spiritual nature of the ghats.", "Take an early morning boat ride."],
        "hotels": ["BrijRama Palace", "Taj Ganges", "Amritara Suryauday Haveli"],
        "avg_food_cost": 600,
        "avg_transport_cost": 300
    },
    "Munnar": {
        "local_foods": ["Idiyappam with Egg Curry", "Kerala Prawn Curry", "Puttu and Kadala Curry"],
        "travel_tips": ["Carry a light jacket round the year.", "Beware of leeches during treks."],
        "hotels": ["Blanket Hotel and Spa", "Windermere Estate", "The Panoramic Getaway"],
        "avg_food_cost": 900,
        "avg_transport_cost": 600
    },
    "Rishikesh": {
        "local_foods": ["Aloo Poori", "Chole Bhature", "Masala Chai"],
        "travel_tips": ["Alcohol and non-veg food are strictly prohibited in the holy city.", "Book rafting in advance."],
        "hotels": ["Aloha On The Ganges", "Taj Rishikesh Resort", "The Roseate Ganges"],
        "avg_food_cost": 700,
        "avg_transport_cost": 400
    },
    "Dubai": {
        "local_foods": ["Shawarma", "Al Harees", "Luqaimat"],
        "travel_tips": ["Dress modestly in public places.", "Use the Metro; it's very efficient."],
        "hotels": ["Burj Al Arab", "Atlantis, The Palm", "JW Marriott Marquis"],
        "avg_food_cost": 3000,
        "avg_transport_cost": 1000
    },
    "Paris": {
        "local_foods": ["Croissants", "Macarons", "Escargots"],
        "travel_tips": ["Learn basic French greetings.", "Beware of pickpockets near tourist attractions."],
        "hotels": ["Hôtel Ritz Paris", "Four Seasons Hotel George V", "Le Meurice"],
        "avg_food_cost": 4500,
        "avg_transport_cost": 1500
    },
    "Tokyo": {
        "local_foods": ["Sushi", "Ramen", "Tempura"],
        "travel_tips": ["Get a Suica or Pasmo card for transit.", "Tipping is not customary in Japan."],
        "hotels": ["Park Hyatt Tokyo", "The Ritz-Carlton, Tokyo", "Aman Tokyo"],
        "avg_food_cost": 3500,
        "avg_transport_cost": 1200
    }
}

new_events = {
    "Agra": {"February": [{"name": "Taj Mahotsav", "desc": "A 10-day festival of art, craft, culture and cuisine."}]},
    "Udaipur": {"March": [{"name": "Mewar Festival", "desc": "Welcoming the arrival of spring."}]},
    "Varanasi": {"November": [{"name": "Dev Deepawali", "desc": "The festival of Kartik Poornima is celebrated with thousands of lamps on the ghats."}]},
    "Munnar": {"October": [{"name": "Neelakurinji Blooming", "desc": "Flowers bloom once in 12 years (check current status)."}]},
    "Rishikesh": {"March": [{"name": "International Yoga Festival", "desc": "Week-long yoga classes and spiritual talks."}]},
    "Dubai": {"January": [{"name": "Dubai Shopping Festival", "desc": "Massive discounts and entertainment across the city."}]},
    "Paris": {"July": [{"name": "Bastille Day", "desc": "Fireworks and parades to celebrate the French National Day."}]},
    "Tokyo": {"April": [{"name": "Cherry Blossom Festival", "desc": "Hanami (flower viewing) in parks."}]}
}

new_emergency = {
    "Agra": {"police": "112", "ambulance": "108", "hospitals": ["S.N. Medical College"]},
    "Udaipur": {"police": "112", "ambulance": "108", "hospitals": ["Maharana Bhupal Government Hospital"]},
    "Varanasi": {"police": "112", "ambulance": "108", "hospitals": ["Sir Sunderlal Hospital (BHU)"]},
    "Munnar": {"police": "112", "ambulance": "108", "hospitals": ["Tata Global Beverages General Hospital"]},
    "Rishikesh": {"police": "112", "ambulance": "108", "hospitals": ["AIIMS Rishikesh"]},
    "Dubai": {"police": "999", "ambulance": "998", "hospitals": ["Rashid Hospital"]},
    "Paris": {"police": "17", "ambulance": "15", "hospitals": ["Hôpital Européen Georges-Pompidou"]},
    "Tokyo": {"police": "110", "ambulance": "119", "hospitals": ["St. Luke's International Hospital"]}
}

new_etiquette = {
    "Agra": ["Dress modestly inside monuments.", "Take off your shoes before entering mosques."],
    "Udaipur": ["Respect Rajput culture and heritage sites.", "Seek permission before taking photos of locals."],
    "Varanasi": ["Do not click photos of cremations at Manikarnika Ghat.", "Dress conservatively, especially around temples."],
    "Munnar": ["Do not pluck tea leaves or trespass into estates without permission.", "Respect the silence in forest areas."],
    "Rishikesh": ["Meat and alcohol are strictly prohibited.", "Dress modestly; cover shoulders and knees in temples and ghats."],
    "Dubai": ["Public displays of affection are strictly forbidden.", "Dress modestly in public areas."],
    "Paris": ["Always say 'Bonjour' when entering a shop.", "Keep your voice down on public transit."],
    "Tokyo": ["Do not eat or talk on the phone while walking or on trains.", "Bow slightly to say thank you or greet someone."]
}

# Helper to load and merge JSON
def update_json(filename, new_data):
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except FileNotFoundError:
        data = {}
        
    for k, v in new_data.items():
        if k not in data:
            data[k] = v
        else:
            if isinstance(v, list):
                for item in v:
                    if item not in data[k]:
                        data[k].append(item)
            elif isinstance(v, dict):
                data[k].update(v)

    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

update_json("places.json", new_places)
update_json("food.json", new_food)
update_json("city_info.json", new_city_info)
update_json("events.json", new_events)
update_json("emergency_info.json", new_emergency)
update_json("etiquette.json", new_etiquette)

print("All JSON files updated with new cities.")
