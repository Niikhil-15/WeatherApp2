import requests
from dotenv import load_dotenv
import os
from dataclasses import dataclass

@dataclass
class WeatherData:
    main: str
    description: str
    icon: str
    temp: float
    # feels_like: float
    # humidity: int
    # visibility: int
    # sunrise: int
    # sunset: int

load_dotenv()
api_key = os.getenv('API_KEY')


def get_location(city_name, state_code, country_code, API_key):
    def query(q: str):
        try:
            resp = requests.get(
                'http://api.openweathermap.org/geo/1.0/direct',
                params={'q': q, 'limit': 1, 'appid': API_key},
                timeout=10
            )
            data = resp.json()
            if isinstance(data, list) and data:
                first = data[0] or {}
                lat = first.get('lat')
                lon = first.get('lon')
                if lat is not None and lon is not None:
                    return lat, lon
        except Exception:
            return None, None
        return None, None

    parts = [p.strip() for p in [city_name or "", state_code or "", country_code or ""] if p]
    attempts = []
    if len(parts) == 3:
        attempts.append(f"{parts[0]},{parts[1]},{parts[2]}")
        attempts.append(f"{parts[0]},{parts[2]}")  # city,country
        attempts.append(f"{parts[0]},{parts[1]}")  # city,state
    elif len(parts) == 2:
        attempts.append(f"{parts[0]},{parts[1]}")
    # Always try city-only as a final fallback
    attempts.append(f"{city_name}")

    for q in attempts:
        lat, lon = query(q)
        if lat is not None and lon is not None:
            return lat, lon
    return None, None

def get_data(lat, lon, api_key = api_key):
    response =  (requests.get(f'https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={api_key}&units=metric')).json()

    data = WeatherData(
        main=response.get("weather")[0].get('main'),
        description=response.get("weather")[0].get('description'),
        icon=response.get("weather")[0].get('icon'),
        temp=round(response.get("main").get('temp'),1)
    )

    return data

def reverse_geocode(lat, lon, api_key = api_key):
    response = (requests.get(f'https://api.openweathermap.org/geo/1.0/reverse?lat={lat}&lon={lon}&limit=1&appid={api_key}')).json()
    if isinstance(response, list) and response:
        item = response[0]
        name = item.get('name')
        state = item.get('state')
        country = item.get('country')
        parts = [p for p in [name, state, country] if p]
        return ", ".join(parts) if parts else None
    return None

def main(city_name, state_name, country_name, api_key = api_key):
    lat, lon = get_location(city_name, state_name, country_name, api_key)
    if lat is None or lon is None:
        return None
    data = get_data(lat, lon, api_key)
    return data


if __name__ == "__main__":
    city = input()
    state = 'JH'
    country = 'India'
    print(main(city,state,country))
