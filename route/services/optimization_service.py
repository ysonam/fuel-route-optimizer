import math
from .fuel_loader import fuel_service

MILES_PER_GALLON = 10
TANK_CAPACITY_GALLONS = 50
MAX_RANGE = MILES_PER_GALLON * TANK_CAPACITY_GALLONS


def haversine(lat1, lon1, lat2, lon2):
    """
    Calculate distance in miles between two lat/lon points
    """
    R = 3959  # Earth radius in miles
    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlambda = math.radians(lon2 - lon1)

    a = math.sin(dphi/2)**2 + math.cos(phi1) * math.cos(phi2) * math.sin(dlambda/2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    return R * c


class FuelOptimizer:

    def optimize(self, route_geometry, total_distance):
        """
        route_geometry = list of [lon, lat]
        """
        fuel_stops = []
        total_cost = 0

        remaining_range = MAX_RANGE
        total_miles_travelled = 0

        previous_point = route_geometry[0]

        for point in route_geometry[1:]:
            lon, lat = point
            prev_lon, prev_lat = previous_point

            segment_distance = haversine(prev_lat, prev_lon, lat, lon)
            total_miles_travelled += segment_distance
            remaining_range -= segment_distance

            # If range getting low, refuel
            if remaining_range < 100:
                nearby = fuel_service.find_nearby_stations(lat, lon, radius_miles=100)

                if nearby.empty:
                    continue

                cheapest = nearby.loc[nearby["Retail Price"].idxmin()]

                gallons_needed = TANK_CAPACITY_GALLONS - (remaining_range / MILES_PER_GALLON)

                cost = gallons_needed * cheapest["Retail Price"]
                total_cost += cost

                fuel_stops.append({
                    "truckstop_name": cheapest["Truckstop Name"],
                    "city": cheapest["City"],
                    "state": cheapest["State"],
                    "price_per_gallon": cheapest["Retail Price"],
                    "gallons_filled": round(gallons_needed, 2),
                    "cost": round(cost, 2),
                })

                remaining_range = MAX_RANGE

            previous_point = point

        total_gallons_used = total_distance / MILES_PER_GALLON

        return {
            "fuel_stops": fuel_stops,
            "total_gallons_used": round(total_gallons_used, 2),
            "total_cost": round(total_cost, 2)
        }


fuel_optimizer = FuelOptimizer()