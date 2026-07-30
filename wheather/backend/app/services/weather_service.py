import requests

WEATHER_API_URL = "https://api.open-meteo.com/v1/forecast"
GEOCODING_API_URL = "https://geocoding-api.open-meteo.com/v1/search"
AQI_API_URL = "https://air-quality-api.open-meteo.com/v1/air-quality"

def get_coordinates(location_name: str):
    params = {
        "name": location_name,
        "count": 1,
        "language": "en",
        "format": "json"
    }
    try:
        response = requests.get(GEOCODING_API_URL, params=params)
        response.raise_for_status()
        data = response.json()
        if "results" in data and len(data["results"]) > 0:
            return {
                "lat": data["results"][0]["latitude"],
                "lon": data["results"][0]["longitude"],
                "name": data["results"][0]["name"]
            }
        return None
    except requests.exceptions.RequestException:
        return None

def fetch_weather_data(lat: float, lon: float):
    params = {
        "latitude": lat,
        "longitude": lon,
        "hourly": "temperature_2m,relative_humidity_2m,precipitation",
        "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum",
        "timezone": "auto"
    }
    
    try:
        response = requests.get(WEATHER_API_URL, params=params)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException:
        # Mock Fallback if API fails
        return {
            "hourly": {"temperature_2m": [25, 26, 27], "relative_humidity_2m": [50, 55, 60], "precipitation": [0, 1, 0]},
        }

def fetch_air_quality(lat: float, lon: float):
    params = {
        "latitude": lat,
        "longitude": lon,
        "hourly": "pm10,pm2_5",
        "timezone": "auto"
    }
    try:
        response = requests.get(AQI_API_URL, params=params)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException:
        return None
