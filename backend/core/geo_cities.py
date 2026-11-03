"""
Geospatial Coastal City & Regional Landfall Risk Engine.
Maintains high-density database of coastal cities, ports, and districts across global
tropical cyclone basins and calculates proximity, ETA, storm surge hazard, and alert tiers.
"""

import math
from typing import List, Dict, Any, Tuple


# Coastal cities, ports, and population centers across major tropical cyclone basins
COASTAL_CITIES_REGISTRY = [
    # --- NORTH INDIAN OCEAN: Bay of Bengal & Arabian Sea ---
    # West Bengal & Odisha (India)
    {"name": "Kolkata", "state": "West Bengal", "country": "India", "basin": "North Indian Ocean", "lat": 22.57, "lon": 88.36, "pop": "15M"},
    {"name": "Digha", "state": "West Bengal", "country": "India", "basin": "North Indian Ocean", "lat": 21.63, "lon": 87.51, "pop": "200K"},
    {"name": "Haldia Port", "state": "West Bengal", "country": "India", "basin": "North Indian Ocean", "lat": 22.03, "lon": 88.06, "pop": "250K"},
    {"name": "Sagar Island", "state": "West Bengal", "country": "India", "basin": "North Indian Ocean", "lat": 21.65, "lon": 88.08, "pop": "220K"},
    {"name": "Kakdwip", "state": "West Bengal", "country": "India", "basin": "North Indian Ocean", "lat": 21.87, "lon": 88.19, "pop": "300K"},
    {"name": "Paradip Port", "state": "Odisha", "country": "India", "basin": "North Indian Ocean", "lat": 20.32, "lon": 86.61, "pop": "100K"},
    {"name": "Puri", "state": "Odisha", "country": "India", "basin": "North Indian Ocean", "lat": 19.81, "lon": 85.83, "pop": "250K"},
    {"name": "Bhubaneswar", "state": "Odisha", "country": "India", "basin": "North Indian Ocean", "lat": 20.30, "lon": 85.82, "pop": "1.2M"},
    {"name": "Balasore", "state": "Odisha", "country": "India", "basin": "North Indian Ocean", "lat": 21.49, "lon": 86.93, "pop": "180K"},
    {"name": "Gopalpur", "state": "Odisha", "country": "India", "basin": "North Indian Ocean", "lat": 19.26, "lon": 84.91, "pop": "80K"},
    
    # Andhra Pradesh & Tamil Nadu (India)
    {"name": "Visakhapatnam", "state": "Andhra Pradesh", "country": "India", "basin": "North Indian Ocean", "lat": 17.69, "lon": 83.22, "pop": "2.4M"},
    {"name": "Kakinada", "state": "Andhra Pradesh", "country": "India", "basin": "North Indian Ocean", "lat": 16.98, "lon": 82.25, "pop": "450K"},
    {"name": "Machilipatnam", "state": "Andhra Pradesh", "country": "India", "basin": "North Indian Ocean", "lat": 16.19, "lon": 81.14, "pop": "200K"},
    {"name": "Nellore", "state": "Andhra Pradesh", "country": "India", "basin": "North Indian Ocean", "lat": 14.44, "lon": 79.99, "pop": "600K"},
    {"name": "Chennai", "state": "Tamil Nadu", "country": "India", "basin": "North Indian Ocean", "lat": 13.08, "lon": 80.27, "pop": "11M"},
    {"name": "Puducherry", "state": "Puducherry", "country": "India", "basin": "North Indian Ocean", "lat": 11.94, "lon": 79.81, "pop": "650K"},
    {"name": "Cuddalore", "state": "Tamil Nadu", "country": "India", "basin": "North Indian Ocean", "lat": 11.75, "lon": 79.77, "pop": "180K"},
    {"name": "Nagapattinam", "state": "Tamil Nadu", "country": "India", "basin": "North Indian Ocean", "lat": 10.77, "lon": 79.84, "pop": "120K"},

    # Gujarat & Maharashtra (India - Arabian Sea)
    {"name": "Mumbai", "state": "Maharashtra", "country": "India", "basin": "North Indian Ocean", "lat": 18.92, "lon": 72.83, "pop": "21M"},
    {"name": "Alibaug", "state": "Maharashtra", "country": "India", "basin": "North Indian Ocean", "lat": 18.64, "lon": 72.87, "pop": "60K"},
    {"name": "Ratnagiri", "state": "Maharashtra", "country": "India", "basin": "North Indian Ocean", "lat": 16.99, "lon": 73.30, "pop": "80K"},
    {"name": "Surat", "state": "Gujarat", "country": "India", "basin": "North Indian Ocean", "lat": 21.17, "lon": 72.83, "pop": "6M"},
    {"name": "Bhavnagar", "state": "Gujarat", "country": "India", "basin": "North Indian Ocean", "lat": 21.76, "lon": 72.15, "pop": "700K"},
    {"name": "Porbandar", "state": "Gujarat", "country": "India", "basin": "North Indian Ocean", "lat": 21.64, "lon": 69.60, "pop": "220K"},
    {"name": "Veraval", "state": "Gujarat", "country": "India", "basin": "North Indian Ocean", "lat": 20.90, "lon": 70.36, "pop": "180K"},
    {"name": "Dwarka", "state": "Gujarat", "country": "India", "basin": "North Indian Ocean", "lat": 22.24, "lon": 68.97, "pop": "50K"},
    {"name": "Kandla Port", "state": "Gujarat", "country": "India", "basin": "North Indian Ocean", "lat": 23.01, "lon": 70.22, "pop": "170K"},

    # Bangladesh
    {"name": "Khepupara (Patuakhali)", "state": "Barisal", "country": "Bangladesh", "basin": "North Indian Ocean", "lat": 21.98, "lon": 90.23, "pop": "350K"},
    {"name": "Mongla Port", "state": "Khulna", "country": "Bangladesh", "basin": "North Indian Ocean", "lat": 22.48, "lon": 89.60, "pop": "200K"},
    {"name": "Chittagong Port", "state": "Chittagong", "country": "Bangladesh", "basin": "North Indian Ocean", "lat": 22.34, "lon": 91.83, "pop": "5.3M"},
    {"name": "Cox's Bazar", "state": "Chittagong", "country": "Bangladesh", "basin": "North Indian Ocean", "lat": 21.43, "lon": 91.98, "pop": "400K"},
    {"name": "Barisal", "state": "Barisal", "country": "Bangladesh", "basin": "North Indian Ocean", "lat": 22.70, "lon": 90.37, "pop": "500K"},
    {"name": "Khulna", "state": "Khulna", "country": "Bangladesh", "basin": "North Indian Ocean", "lat": 22.84, "lon": 89.54, "pop": "1.5M"},
    {"name": "Noakhali", "state": "Chittagong", "country": "Bangladesh", "basin": "North Indian Ocean", "lat": 22.87, "lon": 91.10, "pop": "400K"},
    {"name": "Dhaka", "state": "Dhaka", "country": "Bangladesh", "basin": "North Indian Ocean", "lat": 23.81, "lon": 90.41, "pop": "22M"},

    # Myanmar, Pakistan & Oman
    {"name": "Sittwe", "state": "Rakhine", "country": "Myanmar", "basin": "North Indian Ocean", "lat": 20.15, "lon": 92.90, "pop": "180K"},
    {"name": "Kyaukpyu", "state": "Rakhine", "country": "Myanmar", "basin": "North Indian Ocean", "lat": 19.42, "lon": 93.55, "pop": "60K"},
    {"name": "Yangon", "state": "Yangon", "country": "Myanmar", "basin": "North Indian Ocean", "lat": 16.84, "lon": 96.17, "pop": "5.5M"},
    {"name": "Karachi", "state": "Sindh", "country": "Pakistan", "basin": "North Indian Ocean", "lat": 24.86, "lon": 67.01, "pop": "17M"},
    {"name": "Gwadar", "state": "Balochistan", "country": "Pakistan", "basin": "North Indian Ocean", "lat": 25.13, "lon": 62.33, "pop": "140K"},
    {"name": "Muscat", "state": "Muscat", "country": "Oman", "basin": "North Indian Ocean", "lat": 23.59, "lon": 58.44, "pop": "1.6M"},
    {"name": "Salalah", "state": "Dhofar", "country": "Oman", "basin": "North Indian Ocean", "lat": 17.02, "lon": 54.09, "pop": "340K"},

    # --- WESTERN NORTH PACIFIC ---
    # Philippines
    {"name": "Manila", "state": "NCR", "country": "Philippines", "basin": "Western North Pacific", "lat": 14.60, "lon": 120.98, "pop": "14M"},
    {"name": "Tuguegarao", "state": "Cagayan", "country": "Philippines", "basin": "Western North Pacific", "lat": 17.61, "lon": 121.73, "pop": "170K"},
    {"name": "Aparri", "state": "Cagayan", "country": "Philippines", "basin": "Western North Pacific", "lat": 18.36, "lon": 121.64, "pop": "70K"},
    {"name": "Baler", "state": "Aurora", "country": "Philippines", "basin": "Western North Pacific", "lat": 15.76, "lon": 121.56, "pop": "50K"},
    {"name": "Legazpi", "state": "Albay", "country": "Philippines", "basin": "Western North Pacific", "lat": 13.14, "lon": 123.74, "pop": "210K"},
    {"name": "Tacloban", "state": "Leyte", "country": "Philippines", "basin": "Western North Pacific", "lat": 11.24, "lon": 125.00, "pop": "250K"},
    {"name": "Laoag", "state": "Ilocos Norte", "country": "Philippines", "basin": "Western North Pacific", "lat": 18.20, "lon": 120.60, "pop": "120K"},

    # Japan & Taiwan
    {"name": "Naha (Okinawa)", "state": "Okinawa", "country": "Japan", "basin": "Western North Pacific", "lat": 26.21, "lon": 127.68, "pop": "320K"},
    {"name": "Ishigaki", "state": "Okinawa", "country": "Japan", "basin": "Western North Pacific", "lat": 24.34, "lon": 124.16, "pop": "50K"},
    {"name": "Kagoshima", "state": "Kyushu", "country": "Japan", "basin": "Western North Pacific", "lat": 31.60, "lon": 130.56, "pop": "600K"},
    {"name": "Tokyo", "state": "Kanto", "country": "Japan", "basin": "Western North Pacific", "lat": 35.68, "lon": 139.69, "pop": "37M"},
    {"name": "Osaka", "state": "Kansai", "country": "Japan", "basin": "Western North Pacific", "lat": 34.69, "lon": 135.50, "pop": "19M"},
    {"name": "Taipei", "state": "Northern Taiwan", "country": "Taiwan", "basin": "Western North Pacific", "lat": 25.03, "lon": 121.57, "pop": "7M"},
    {"name": "Hualien", "state": "Eastern Taiwan", "country": "Taiwan", "basin": "Western North Pacific", "lat": 23.98, "lon": 121.60, "pop": "100K"},
    {"name": "Kaohsiung", "state": "Southern Taiwan", "country": "Taiwan", "basin": "Western North Pacific", "lat": 22.63, "lon": 120.30, "pop": "2.7M"},

    # China & Vietnam
    {"name": "Hong Kong", "state": "SAR", "country": "China", "basin": "Western North Pacific", "lat": 22.32, "lon": 114.17, "pop": "7.5M"},
    {"name": "Shenzhen", "state": "Guangdong", "country": "China", "basin": "Western North Pacific", "lat": 22.54, "lon": 114.06, "pop": "17M"},
    {"name": "Guangzhou", "state": "Guangdong", "country": "China", "basin": "Western North Pacific", "lat": 23.13, "lon": 113.26, "pop": "19M"},
    {"name": "Haikou", "state": "Hainan", "country": "China", "basin": "Western North Pacific", "lat": 20.04, "lon": 110.35, "pop": "2.9M"},
    {"name": "Sanya", "state": "Hainan", "country": "China", "basin": "Western North Pacific", "lat": 18.25, "lon": 109.51, "pop": "1M"},
    {"name": "Shanghai", "state": "Shanghai", "country": "China", "basin": "Western North Pacific", "lat": 31.23, "lon": 121.47, "pop": "28M"},
    {"name": "Da Nang", "state": "Central Coast", "country": "Vietnam", "basin": "Western North Pacific", "lat": 16.05, "lon": 108.20, "pop": "1.2M"},

    # --- SOUTH INDIAN OCEAN ---
    # East Africa & Islands
    {"name": "Mombasa", "state": "Coast", "country": "Kenya", "basin": "South Indian Ocean", "lat": -4.04, "lon": 39.67, "pop": "1.4M"},
    {"name": "Malindi", "state": "Coast", "country": "Kenya", "basin": "South Indian Ocean", "lat": -3.22, "lon": 40.12, "pop": "120K"},
    {"name": "Lamu", "state": "Coast", "country": "Kenya", "basin": "South Indian Ocean", "lat": -2.27, "lon": 40.90, "pop": "30K"},
    {"name": "Dar es Salaam", "state": "Coastal", "country": "Tanzania", "basin": "South Indian Ocean", "lat": -6.79, "lon": 39.28, "pop": "7.4M"},
    {"name": "Zanzibar City", "state": "Zanzibar", "country": "Tanzania", "basin": "South Indian Ocean", "lat": -6.16, "lon": 39.20, "pop": "500K"},
    {"name": "Beira", "state": "Sofala", "country": "Mozambique", "basin": "South Indian Ocean", "lat": -19.84, "lon": 34.84, "pop": "530K"},
    {"name": "Maputo", "state": "Maputo", "country": "Mozambique", "basin": "South Indian Ocean", "lat": -25.97, "lon": 32.57, "pop": "1.2M"},
    {"name": "Toamasina", "state": "Atsinanana", "country": "Madagascar", "basin": "South Indian Ocean", "lat": -18.15, "lon": 49.40, "pop": "330K"},
    {"name": "Port Louis", "state": "Black River", "country": "Mauritius", "basin": "South Indian Ocean", "lat": -20.16, "lon": 57.50, "pop": "150K"},
    {"name": "Saint-Denis", "state": "Réunion", "country": "France", "basin": "South Indian Ocean", "lat": -20.88, "lon": 55.45, "pop": "150K"},

    # --- NORTH ATLANTIC & GULF OF MEXICO ---
    {"name": "Miami", "state": "Florida", "country": "USA", "basin": "North Atlantic", "lat": 25.76, "lon": -80.19, "pop": "6.2M"},
    {"name": "Tampa", "state": "Florida", "country": "USA", "basin": "North Atlantic", "lat": 27.95, "lon": -82.46, "pop": "3.2M"},
    {"name": "New Orleans", "state": "Louisiana", "country": "USA", "basin": "North Atlantic", "lat": 29.95, "lon": -90.07, "pop": "1.3M"},
    {"name": "Houston", "state": "Texas", "country": "USA", "basin": "North Atlantic", "lat": 29.76, "lon": -95.37, "pop": "7.1M"},
    {"name": "Cancun", "state": "Quintana Roo", "country": "Mexico", "basin": "North Atlantic", "lat": 21.16, "lon": -86.85, "pop": "900K"},
    {"name": "San Juan", "state": "San Juan", "country": "Puerto Rico", "basin": "North Atlantic", "lat": 18.47, "lon": -66.11, "pop": "2.4M"},
    {"name": "Havana", "state": "Havana", "country": "Cuba", "basin": "North Atlantic", "lat": 23.11, "lon": -82.37, "pop": "2.1M"}
]


def calculate_haversine_distance_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Calculates great-circle distance between two decimal coordinates in kilometers."""
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    delta_phi = math.radians(lat2 - lat1)
    delta_lambda = math.radians(lon2 - lon1)

    a = math.sin(delta_phi / 2.0) ** 2 + math.cos(phi1) * math.cos(phi2) * (math.sin(delta_lambda / 2.0) ** 2)
    c = 2.0 * math.atan2(math.sqrt(a), math.sqrt(1.0 - a))
    return 6371.0 * c


def evaluate_coastal_city_impact(
    current_lat: float,
    current_lon: float,
    vmax_kts: float,
    forecast_track: List[Dict[str, Any]],
    max_search_radius_km: float = 650.0
) -> List[Dict[str, Any]]:
    """
    Evaluates which coastal cities/districts are within the cyclone's trajectory cone.
    Calculates closest point of approach (CPA), ETA in hours, storm surge, and alert level.
    """
    track_points = [(current_lat, current_lon, 0)]  # (lat, lon, horizon_hours)
    for pt in forecast_track:
        h = pt.get("horizon_h", 0)
        t_lat = pt.get("lat")
        t_lon = pt.get("lon")
        if t_lat is not None and t_lon is not None:
            track_points.append((float(t_lat), float(t_lon), int(h)))

    impacted_cities = []

    for city in COASTAL_CITIES_REGISTRY:
        c_lat = city["lat"]
        c_lon = city["lon"]

        # Calculate minimum distance to any point along the forecast trajectory
        min_dist = float("inf")
        cpa_horizon = 0

        for t_lat, t_lon, h in track_points:
            d = calculate_haversine_distance_km(t_lat, t_lon, c_lat, c_lon)
            if d < min_dist:
                min_dist = d
                cpa_horizon = h

        # Only evaluate cities within impact range
        if min_dist <= max_search_radius_km:
            # Impact severity & alert level
            if min_dist <= 75.0 and vmax_kts >= 64:
                alert_level = "RED_ALERT"
                alert_text = "RED ALERT (DIRECT LANDFALL ZONE)"
                directive = "Mandatory evacuation of coastal strip and flood plains."
                action_badge = "CRITICAL EVACUATION"
            elif min_dist <= 160.0 or (min_dist <= 220.0 and vmax_kts >= 85):
                alert_level = "ORANGE_ALERT"
                alert_text = "ORANGE ALERT (SEVERE GALE & SURGE)"
                directive = "Prepare cyclone shelters, suspend port operations, secure vessels."
                action_badge = "HIGH DANGER"
            else:
                alert_level = "YELLOW_ALERT"
                alert_text = "YELLOW ALERT (COASTAL WATCH)"
                directive = "Monitor advisory updates; avoid offshore maritime activities."
                action_badge = "ADVISORY WATCH"

            # Decay factor for wind at distance: V(r) = Vmax * (Rmax / r)^0.5
            dist_factor = max(0.25, 1.0 - (min_dist / 450.0) ** 0.8)
            estimated_peak_wind_kts = round(vmax_kts * dist_factor, 1)
            estimated_peak_wind_kmh = round(estimated_peak_wind_kts * 1.852, 1)

            # Storm surge estimate based on intensity and proximity
            surge_base = max(0.5, ((vmax_kts - 34.0) / 18.0) * 0.95)
            surge_proximity = max(0.3, 1.0 - (min_dist / 180.0))
            estimated_surge_m = round(surge_base * surge_proximity, 2)

            eta_text = f"+{cpa_horizon}h" if cpa_horizon > 0 else "IMMINENT / CURRENT PASS"

            impacted_cities.append({
                "city": city["name"],
                "region": city["state"],
                "country": city["country"],
                "population": city["pop"],
                "lat": c_lat,
                "lon": c_lon,
                "distance_km": round(min_dist, 1),
                "cpa_horizon_hours": cpa_horizon,
                "eta_text": eta_text,
                "alert_level": alert_level,
                "alert_text": alert_text,
                "action_badge": action_badge,
                "action_directive": directive,
                "peak_wind_kts": estimated_peak_wind_kts,
                "peak_wind_kmh": estimated_peak_wind_kmh,
                "surge_height_m": estimated_surge_m
            })

    # Sort primarily by alert priority, then by proximity
    priority_order = {"RED_ALERT": 0, "ORANGE_ALERT": 1, "YELLOW_ALERT": 2}
    impacted_cities.sort(key=lambda x: (priority_order.get(x["alert_level"], 3), x["distance_km"]))

    return impacted_cities

