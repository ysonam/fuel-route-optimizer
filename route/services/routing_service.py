import requests
from django.conf import settings
from django.core.cache import cache
import polyline 

class RoutingService:

    BASE_URL = "https://api.openrouteservice.org/v2/directions/driving-car"


    def get_route(self, start, end):
        cache_key = f"route_{start}_{end}"
        cached = cache.get(cache_key)

        if cached:
            return cached

        headers = {
            "Authorization": settings.ORS_API_KEY,
            "Content-Type": "application/json"
        }

        body = {
            "coordinates": self._geocode_locations(start, end)
        }

        response = requests.post(self.BASE_URL, json=body, headers=headers)

        if response.status_code != 200:
            raise Exception(f"Routing API Error: {response.text}")

        data = response.json()

        route = data["routes"][0]

        encoded_geometry = route["geometry"]
        decoded_geometry = polyline.decode(encoded_geometry)

        geometry = [[lon, lat] for lat, lon in decoded_geometry]

        distance_meters = route["summary"]["distance"]

        result = {
            "geometry": geometry,
            "distance_miles": distance_meters / 1609.34
        }

        cache.set(cache_key, result, timeout=60 * 60)

        return result
    

    def _geocode_locations(self, start, end):
        """
        Uses ORS geocoding endpoint
        """
        def geocode(place):
            url = f"https://api.openrouteservice.org/geocode/search?api_key={settings.ORS_API_KEY}&text={place}"
            res = requests.get(url)
            res_data = res.json()
            coords = res_data["features"][0]["geometry"]["coordinates"]
            return coords

        start_coords = geocode(start)
        end_coords = geocode(end)

        return [start_coords, end_coords]


routing_service = RoutingService()