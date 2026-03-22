from flask import Flask, render_template, request, session, redirect, url_for, flash
import json
import random
import math
import requests
import uuid
import itertools

app = Flask(__name__)
app.secret_key = 'exploreease_secret_key_123'

from typing import Dict, List, Any, cast
with open('places.json', 'r', encoding='utf-8') as f:
    places: Dict[str, List[Dict[str, Any]]] = json.load(f)

try:
    with open('food.json', 'r', encoding='utf-8') as f:
        food_data = json.load(f)
except FileNotFoundError:
    food_data = {}

try:
    with open('city_info.json', 'r', encoding='utf-8') as f:
        city_info_data = json.load(f)
except FileNotFoundError:
    city_info_data = {}

try:
    with open('events.json', 'r', encoding='utf-8') as f:
        events_data = json.load(f)
except FileNotFoundError:
    events_data = {}

try:
    with open('emergency_info.json', 'r', encoding='utf-8') as f:
        emergency_info_data = json.load(f)
except FileNotFoundError:
    emergency_info_data = {}

try:
    with open('etiquette.json', 'r', encoding='utf-8') as f:
        etiquette_data = json.load(f)
except FileNotFoundError:
    etiquette_data = {}

transport_info_data = {
    "Warangal": {"auto": "₹20-50 per 3km", "bus": "Local buses available, ₹10-20", "special": "Shared autos are very common and cheap."},
    "Goa": {"bike_rental": "₹300-500/day", "taxi": "Prepaid taxis available, expensive", "bus": "Kadamba buses connect major beaches"},
    "Mumbai": {"local_train": "Fastest way, ₹5-20", "metro": "Growing network, AC and clean", "auto": "Metered autos available in suburbs", "bus": "BEST buses cover all areas"},
    "Delhi": {"metro": "Extensive network, best way to travel", "auto": "Use meters or Ola/Uber", "bus": "DTC buses are frequent"},
    "Pondicherry": {"bike_rental": "₹200-400/day", "auto": "Negotiate before riding", "bus": "Local buses for outer areas"},
    "Jaipur": {"auto": "Negotiate hard or use Uber/Ola", "e_rickshaw": "Great for short distances", "metro": "Limited reach but good"},
    "Manali": {"auto": "Fares are fixed but relatively high", "taxi": "Required for Rohtang/Solang", "bus": "Local HPTDC buses available"},
    "Bali": {"scooter_rental": "IDR 60k-100k/day", "taxi": "Use Bluebird taxis", "ride_app": "Gojek / Grab are very popular"},
    "Agra": {"auto": "Use Ola/Uber or prepaid autos", "e_rickshaw": "Good for near Taj", "taxi": "Available"},
    "Udaipur": {"auto": "Negotiate fare", "taxi": "Ola/Uber available for long distance", "boat": "Required for Lake Pichola"},
    "Varanasi": {"auto": "Narrow streets mean walking is often best", "e_rickshaw": "Good for longer city routes", "boat": "Classic way to view ghats"},
    "Munnar": {"taxi": "Local jeeps or taxis are standard", "bus": "State buses inter-city"},
    "Rishikesh": {"auto": "Shared Vikram autos are common", "taxi": "Private taxis for outer trips"},
    "Dubai": {"metro": "Incredible clean and efficient", "taxi": "RTA taxis are reasonably priced", "tram": "Available in Marina"},
    "Paris": {"metro": "Extensive, fast, but beware pickpockets", "bus": "Good for views", "RER": "Faster suburban rail"},
    "Tokyo": {"metro": "Use Passmo/Suica card, best in world", "train": "JR lines cover most loops", "taxi": "Immaculate but very expensive"}
}

city_descriptions = {
    "Warangal": "Once the capital of the Kakatiya dynasty, Warangal is a city where history speaks through magnificent stones, grand forts, and serene lakes. Experience the architectural brilliance of South India here.",
    "Goa": "The pearl of the orient! Goa isn't just a destination, it's a state of mind. Famous for its pristine beaches, Portuguese heritage, vibrant nightlife, and mouth-watering seafood.",
    "Mumbai": "The city that never sleeps. Mumbai is a dazzling metropolis of dreams, combining colonial architecture, bustling markets, and the majestic Arabian Sea coastline.",
    "Delhi": "A mesmerizing blend of the ancient and the modern. Delhi holds centuries of empires within its crumbling forts alongside a towering contemporary skyline.",
    "Pondicherry": "A slice of France in India. Stroll through mustard-yellow colonial villas, enjoy the tranquil promenades, and find inner peace in the spiritual aura of Auroville.",
    "Jaipur": "The Pink City of India. Dive into royal heritage with magnificent palaces, ancient forts, bustling colorful bazaars, and traditional Rajasthani culture.",
    "Manali": "A high-altitude Himalayan resort town. Famous for its cool climate, snow-capped peaks, adventure sports, and scenic valley views.",
    "Bali": "An Indonesian paradise. Renowned for its iconic rice terraces, beautiful beaches, ornate Hindu temples, and vibrant arts and culture scene.",
    "Agra": "Home of the Taj Mahal, Agra captures the glory of the Mughal empire through its spellbinding monuments and forts.",
    "Udaipur": "The City of Lakes. Famous for romantic palaces, narrow streets, and exquisite Rajasthani architecture.",
    "Varanasi": "One of the world's oldest continually inhabited cities, offering intense spiritual experiences along the sacred River Ganges.",
    "Munnar": "A tranquil hill station characterized by endless emerald green tea plantations and cool mist.",
    "Rishikesh": "The yoga capital of the world, offering serene ashrams and thrilling adventure sports along the holy Ganges.",
    "Dubai": "A futuristic metropolis in the desert boasting the tallest buildings, largest malls, and extravagant luxury.",
    "Paris": "The City of Light. Renowned worldwide for romance, fashion, spectacular art museums, and incredible cuisine.",
    "Tokyo": "A dizzying mix of hyper-modern neon streetscapes and ancient, quiet Shinto shrines."
}

def get_unique_categories():
    categories = set()
    for city_places in places.values():
        for place in city_places:
            categories.add(place['type'])
    return sorted(list(categories))

def format_time(hours_float: float):
    hours_float = float(hours_float)
    hours_int = int(hours_float)
    minutes = int(round((hours_float - hours_int) * 60))
    if minutes == 60:
        hours_int += 1
        minutes = 0
    period = "AM"
    if hours_int >= 12:
        period = "PM"
    display_hour = hours_int
    if display_hour > 12:
        display_hour -= 12
    if display_hour == 0:
        display_hour = 12
    return f"{display_hour:02d}:{minutes:02d} {period}"

def get_weather(lat, lng) -> str:
    try:
        url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lng}&current_weather=true"
        res = requests.get(url, timeout=2)
        if res.status_code == 200:
            data = res.json()["current_weather"]
            temp = data.get("temperature", "?")
            c = data.get("weathercode", 0)
            if c <= 1: return f"☀️ {temp}°C - Clear/Sunny"
            if c <= 3: return f"⛅ {temp}°C - Partly Cloudy"
            if 45 <= c <= 48: return f"🌫️ {temp}°C - Foggy"
            if 51 <= c <= 67: return f"🌧️ {temp}°C - Rainy"
            if 71 <= c <= 77: return f"❄️ {temp}°C - Snowy"
            if 80 <= c <= 82: return f"🌦️ {temp}°C - Showers"
            if 95 <= c <= 99: return f"⛈️ {temp}°C - Thunderstorm"
            return f"🌤️ {temp}°C - Pleasant"
    except Exception:
        pass
    return "🌤️ Weather data unavailable"

def get_distance_and_mode(lat1, lon1, lat2, lon2, current_time=12.0):
    # Simulated Live Traffic Multiplier (rush hours: 8-10 AM, 5-8 PM)
    traffic_multiplier = 1.0
    if (8.0 <= current_time <= 10.0) or (17.0 <= current_time <= 20.0):
        traffic_multiplier = random.uniform(1.3, 1.8) # 30-80% slower
        
    # Try OSRM route for accurate driving distance & time
    try:
        url = f"http://router.project-osrm.org/route/v1/driving/{lon1},{lat1};{lon2},{lat2}?overview=false"
        res = requests.get(url, timeout=2)
        if res.status_code == 200:
            data = res.json()
            if data.get("code") == "Ok":
                dist_km = data["routes"][0]["distance"] / 1000.0
                time_hrs = (data["routes"][0]["duration"] / 3600.0) * traffic_multiplier
                return format_distance_mode(dist_km, traffic_multiplier > 1.2), time_hrs
    except Exception:
        pass
    # Haversine fallback
    R = 6371.0
    lat1_r, lat2_r = math.radians(lat1), math.radians(lat2)
    d_lat = math.radians(lat2 - lat1)
    d_lon = math.radians(lon2 - lon1)
    a = math.sin(d_lat/2)**2 + math.cos(lat1_r)*math.cos(lat2_r)*(math.sin(d_lon/2)**2)
    dist_km = R * (2 * math.atan2(math.sqrt(a), math.sqrt(1-a)))
    time_hrs = (dist_km / 30.0) * traffic_multiplier # roughly 30km/h average city speed
    return format_distance_mode(dist_km, traffic_multiplier > 1.2), time_hrs
    
def format_distance_mode(dist_km, high_traffic=False):
    traffic_label = " 🔴 Heavy Traffic" if high_traffic else ""
    if dist_km < 1.0:
        minutes = int(dist_km * 12) or 1
        return f"🚶 Walk {minutes} mins ({dist_km:.1f} km)"
    elif dist_km < 5.0:
        minutes = int(dist_km * 4 * (1.5 if high_traffic else 1.0)) # 15km/h for auto in city
        return f"🛺 Auto (~{minutes} mins, {dist_km:.1f} km){traffic_label}"
    else:
        minutes = int(dist_km * 3 * (1.5 if high_traffic else 1.0)) # 20km/h cab inside city
        return f"🚕 Cab (~{minutes} mins, {dist_km:.1f} km){traffic_label}"

@app.route('/')
def home():
    cities = list(places.keys())
    return render_template("index.html", cities=cities, categories=get_unique_categories(), session=session)

@app.route('/plan', methods=['POST'])
def plan():
    cities: List[str] = request.form.getlist('city')
    if not cities:
        # Fallback if somehow empty
        city = request.form.get('city')
        cities = [city] if isinstance(city, str) else ["Goa"]
        
    days_str = request.form.get('days')
    month = request.form.get('month', '')
    user_lat_str = request.form.get('user_lat')
    user_lng_str = request.form.get('user_lng')
    selected_categories = request.form.getlist('categories')
    ai_mode = request.form.get('ai_mode') == 'on'
    
    user_lat, user_lng = None, None
    if user_lat_str and user_lng_str:
        try:
            user_lat = float(user_lat_str)
            user_lng = float(user_lng_str)
        except ValueError:
            pass
            
    # Calculate days per city
    total_days: int = 0
    if days_str and isinstance(days_str, str) and days_str.strip() != "":
        try: total_days = int(days_str)
        except Exception: total_days = int(len(cities))
    else:
        total_days = int(len(cities)) * 2 # Default 2 days per city if not specified
        
    days_per_city: int = max(1, total_days // int(max(1, len(cities))))
    
    # Generate itinerary for each city
    itinerary: List[Dict[str, Any]] = []
    map_markers = []
    local_foods = []
    travel_tips = []
    hotels = []
    budget = {"entry_fees": 0, "food": 0, "transport": 0, "total": 0, "per_day": 0}
    trip_summary = {"days": 0, "places": 0, "meals": 0, "total_stops": 0}
    events = []
    weather_info: str = ""
    weather_icon: str = ""
    
    current_day_offset = 1
    
    city_desc = city_descriptions.get(cities[0], f"A beautiful trip across {len(cities)} cities.")
    if len(cities) > 1:
        city_desc = f"An epic journey covering {', '.join(cities)}."
        
    if ai_mode:
        adjectives = ["spectacular", "unforgettable", "mind-blowing", "extraordinary", "magical"]
        prefix = random.choice(adjectives).capitalize()
        city_desc = f"✨ AI Optimized ✨ {prefix}! {city_desc} Tailored specifically for your selected interests: {', '.join(selected_categories) if selected_categories else 'everything'}."
        
    # How to reach link (from user to first city)
    how_to_reach = ""
    if user_lat and user_lng and cities:
        # Generic google flights link from lat lng
        how_to_reach = f"https://www.google.com/travel/flights?q=Flights+from+{user_lat},{user_lng}+to+{cities[0]}+City"
        
    for city in cities:
        city_places: List[Dict[str, Any]] = cast(List[Dict[str, Any]], places.get(city, []))
        filtered_places: List[Dict[str, Any]] = []
        if selected_categories:
            filtered_places = [p for p in city_places if isinstance(p, dict) and p.get('type') in selected_categories]
        else:
            filtered_places = [cast(Dict[str, Any], p) for p in city_places]
            
        random.shuffle(filtered_places)
        
        places_per_day: int = 0
        try:
            places_per_day = int(len(filtered_places)) // int(days_per_city)
            if places_per_day < 1 and len(filtered_places) > 0: places_per_day = 1
        except Exception:
            places_per_day = 0
        
        fd: Dict[str, Any] = cast(Dict[str, Any], food_data)
        city_food: Dict[str, Any] = fd.get(city, {})
        
        # Weather
        if not weather_info and filtered_places and 'lat' in filtered_places[0]:
            w = get_weather(filtered_places[0]['lat'], filtered_places[0]['lng'])
            weather_info = f"{city}: {w}"
            weather_icon = w.split(' ')[0] if ' ' in w else ""
            
        # Events
        if month and city in events_data and month in events_data[city]:
            for ev in events_data[city][month]:
                events.append({"city": city, "name": ev["name"], "desc": ev["desc"]})
                
        # City Info
        c_info: dict = city_info_data.get(city, {})
        local_foods.extend(c_info.get('local_foods', []))
        travel_tips.extend([f"[{city}] {t}" for t in c_info.get('travel_tips', [])])
        hotels.extend(c_info.get('hotels', []))
        
        avg_food_cost = c_info.get('avg_food_cost', 500)
        avg_transport_cost = c_info.get('avg_transport_cost', 300)
        
        budget["food"] += days_per_city * avg_food_cost
        budget["transport"] += days_per_city * avg_transport_cost
        
        for i in range(days_per_city):
            start_idx: int = int(int(i) * int(places_per_day))
            day_places = list(itertools.islice(filtered_places, start_idx, start_idx + int(places_per_day)))
            
            if not day_places and i > 0: break
            
            class Tracker:
                time: Any
                lat: Any
                lon: Any
                
            tracker = Tracker()
            tracker.time = 8.5
            tracker.lat = None
            tracker.lon = None
            day_schedule = []
            if current_day_offset == 1 and user_lat is not None:
                tracker.lat, tracker.lon = user_lat, user_lng
            
            def add_item(item, is_food=False):
                if 'lat' in item and 'lng' in item:
                    if tracker.lat is not None and tracker.lon is not None:
                        dist_str, add_time = get_distance_and_mode(tracker.lat, tracker.lon, item['lat'], item['lng'])
                        if current_day_offset == 1 and len(day_schedule) == 0 and user_lat is not None:
                            item['distance_info'] = f"{dist_str} (From current location)"
                        else:
                            item['distance_info'] = dist_str
                        tracker.time += add_time
                    else:
                        item['distance_info'] = "Start location"
                    tracker.lat, tracker.lon = item['lat'], item['lng']
                    
                    map_markers.append({
                        "lat": item['lat'], "lng": item['lng'], 
                        "name": item['name'], "type": item.get('type', ''), "day": current_day_offset
                    })
                else:
                    item['distance_info'] = "Distance unknown"
                    
                item['time_label'] = format_time(tracker.time)
                item['is_food'] = is_food
                day_schedule.append(item)
                tracker.time += item.get('duration_hours', 1.0)
                
                if not is_food:
                    fee_str = item.get('entry_fee', 'Free')
                    if fee_str and fee_str not in ('Free', 'N/A'):
                        import re
                        nums = re.findall(r'[\d,]+', fee_str.replace(',', ''))
                        if nums:
                            try: budget["entry_fees"] += int(nums[0])
                            except ValueError: pass
            
            # Safe random choice helper
            def safe_choice(lst, default):
                return random.choice(lst).copy() if lst else default.copy()

            # Breakfast
            default_bfast = {"name": f"Local Breakfast in {city}", "lat": day_places[0].get('lat',0) if day_places else 0, "lng": day_places[0].get('lng',0) if day_places else 0}
            bfast = safe_choice(city_food.get("breakfast", []), default_bfast)
            bfast.update({"type": "Breakfast", "description": "Start your day with highly rated breakfast.", "duration_hours": 1.0})
            add_item(bfast, True)
            
            lunch_added = False
            for place in day_places:
                if tracker.time >= 13.0 and not lunch_added:
                    default_lunch = {"name": f"Local Lunch in {city}", "lat": place.get('lat', 0), "lng": place.get('lng', 0)}
                    lunch = safe_choice(city_food.get("lunch", []), default_lunch)
                    lunch.update({"type": "Lunch", "description": "Time for a delicious afternoon meal.", "duration_hours": 1.0})
                    add_item(lunch, True)
                    lunch_added = True
                add_item(place.copy(), False)
                
            if not lunch_added and tracker.time >= 13.0:
                default_lunch = {"name": f"Local Lunch in {city}", "lat": tracker.lat or 0, "lng": tracker.lon or 0}
                lunch = safe_choice(city_food.get("lunch", []), default_lunch)
                lunch.update({"type": "Lunch", "description": "Late afternoon meal break.", "duration_hours": 1.0})
                add_item(lunch, True)
                
            if tracker.time < 19.0: tracker.time = 19.0
            
            default_dinner = {"name": f"Amazing Dinner in {city}", "lat": tracker.lat or 0, "lng": tracker.lon or 0}
            dinner = safe_choice(city_food.get("dinner", []), default_dinner)
            dinner.update({"type": "Dinner", "description": "Wrap up your day with a fantastic dinner.", "duration_hours": 1.5})
            add_item(dinner, True)
            
            itinerary.append({"day": current_day_offset, "city": city, "places": day_schedule})
            current_day_offset += 1

    # Packing List Logic
    packing_list = ["Government ID", "Water Bottle", "Power Bank", "Comfortable Walking Shoes"]
    if "Rain" in str(weather_info) or "Showers" in str(weather_info) or "⛈️" in str(weather_icon):
        packing_list.extend(["Umbrella / Raincoat", "Waterproof Bag"])
    if "Sunny" in weather_info or "Clear" in weather_info or "☀️" in weather_icon:
        packing_list.extend(["Sunglasses", "Sunscreen", "Cap/Hat"])
    if "Snow" in weather_info or "❄️" in weather_icon:
        packing_list.extend(["Heavy Jacket", "Thermal Wear", "Snow Boots"])
        
    cats = [c.lower() for c in selected_categories]
    if any("trek" in c or "hike" in c or "nature" in c for c in cats):
        packing_list.extend(["Trekking Boots", "Insect Repellent", "First Aid Kit"])
    if any("beach" in c for c in cats):
        packing_list.extend(["Swimwear", "Beach Towel", "Flip Flops"])
    if any("temple" in c or "spiritual" in c for c in cats):
        packing_list.extend(["Modest Clothing (Covering shoulders and knees)"])

    # Finalize Budget & Summary
    budget["total"] = budget["entry_fees"] + budget["food"] + budget["transport"]
    actual_days = len(itinerary)
    budget["per_day"] = round(budget["total"] / actual_days) if actual_days > 0 else 0
    
    trip_summary["days"] = actual_days
    places_list = [p for d in itinerary for p in d.get('places', []) if not p.get('is_food')]
    meals_list = [p for d in itinerary for p in d.get('places', []) if p.get('is_food')]
    
    trip_summary["places"] = len(places_list)
    trip_summary["meals"] = len(meals_list)
    trip_summary["total_stops"] = len(places_list) + len(meals_list)
    
    local_foods = list(itertools.islice(set(local_foods), 8)) # Deduplicate and limit

    # Feature 9: Emergency Hub Data
    emergency_info = {}
    if cities and cities[0] in emergency_info_data:
        emergency_info = emergency_info_data[cities[0]]

    # Feature 10: Cultural Etiquette Guide
    etiquette_info = []
    if cities and cities[0] in etiquette_data:
        etiquette_info = etiquette_data[cities[0]]

    # Smart Alerts
    smart_alerts = []
    if "Rain" in weather_info or "Showers" in weather_info or "⛈️" in weather_icon:
        smart_alerts.append({"type": "warning", "message": "Rain expected. Plan for indoor alternatives."})
    if "Snow" in weather_info or "❄️" in weather_icon:
        smart_alerts.append({"type": "info", "message": "Snow conditions detected. Check road closures."})
    if month in ["April", "May", "June"]:
        smart_alerts.append({"type": "warning", "message": f"High temperatures common in {month}. Stay hydrated!"})
    if not smart_alerts:
        smart_alerts.append({"type": "success", "message": "Weather conditions look optimal for traveling!"})

    # Transport Guide
    city_transport = transport_info_data.get(cities[0], {}) if cities else {}

    trip_uuid = str(uuid.uuid4())

    return render_template("result.html", 
                           city=', '.join(cities), 
                           city_desc=city_desc, 
                           itinerary=itinerary, 
                           weather=weather_info, 
                           map_markers=json.dumps(map_markers), 
                           local_foods=local_foods, 
                           travel_tips=travel_tips, 
                           hotels=hotels, 
                           budget=budget, 
                           trip_summary=trip_summary,
                           packing_list=packing_list,
                           events=events,
                           emergency_info=emergency_info,
                           how_to_reach=how_to_reach,
                           smart_alerts=smart_alerts,
                           city_transport=city_transport,
                           etiquette_rules=etiquette_info,
                           ai_mode=ai_mode,
                           trip_uuid=trip_uuid,
                           is_shared=False)

if __name__ == "__main__":
    extra_dirs = ['.']
    extra_files = ['places.json', 'food.json', 'city_info.json', 'events.json', 'emergency_info.json', 'etiquette.json']
    app.run(debug=True, extra_files=extra_files)