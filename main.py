import requests
from datetime import datetime, timedelta

"""
Weather API client for fetching weather data.

get latitude and longitude from location name
use coords to search for the forecast in the forecast url
print out the weather data

"""

base_search_url = "https://geocoding-api.open-meteo.com/v1/search"
base_forecast_url = "https://api.open-meteo.com/v1/forecast"

def get_coords(location: str):
    response = requests.get(f"{base_search_url}", params={"name": location})
    
    try:
        response.raise_for_status()
        data = response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching coordinates: {e}")
        return None

    if data and "results" in data and len(data["results"]) > 0:
        print(f"Coordinates for {location}: {data['results'][0]['latitude']}, {data['results'][0]['longitude']}")
        return data["results"][0]['latitude'], data["results"][0]['longitude']
    

def get_forecast(latitude: float, longitude: float):
    response = requests.get(
        base_forecast_url,
        params={
            'latitude': latitude,
            'longitude': longitude,
            'current': "temperature_2m,wind_speed_10m,precipitation",
            'timezone': 'Asia/Manila'
        }
    )
    try:
        response.raise_for_status()
        data = response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error getting forecast: {e}")
        return None

    current = data.get("current")
    if not current:
        print("No current weather data available.")
        return

    # calculate start/end time
    end_time = datetime.fromisoformat(current["time"])
    start_time = end_time - timedelta(seconds=current["interval"])

    print(f"Valid from {start_time.strftime('%H:%M')} to {end_time.strftime('%H:%M')}")
    for k, v in current.items():
        if k not in {"interval"}:
            print(f"{k}: {v}")


def main():
    location = input("Please enter a city name: ")
    
    coords = get_coords(location)
    if coords:
        latitude, longitude = coords
        print(f"Weather Forecast : {location}")
        get_forecast(latitude, longitude)
    else:
        print("Could not retrieve coordinates for the specified location.")

if __name__ == "__main__":
    main()