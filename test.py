from typing import Dict, List, Any

places: Dict[str, List[Dict[str, Any]]] = {}
for city, spots in places.items():
    for spot in spots:
        unique_images = []
        spot['photos'] = unique_images[:3]
