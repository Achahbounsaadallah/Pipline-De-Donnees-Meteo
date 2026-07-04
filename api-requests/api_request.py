import requests
api_url = "http://api.weatherstack.com/current?access_key=243d17ac25e0e8f35e902d7c404ffad0&query=New York"

def fetch_data():
    print("Fetching Weather Data from WeatherStack")
    try:

        response = requests.get(api_url)
        response.raise_for_status()
        print("API response received successfully.")
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")
        raise


def mock_fetch_data():
    return {'request': {'type': 'City', 'query': 'New York, United States of America', 'language': 'en', 'unit': 'm'}, 'location': {'name': 'New York', 'country': 'United States of America', 'region': 'New York', 'lat': '40.714', 'lon': '-74.006', 'timezone_id': 'America/New_York', 'localtime': '2026-06-21 18:30', 'localtime_epoch': 1782066600, 'utc_offset': '-4.0'}, 'current': {'observation_time': '10:30 PM', 'temperature': 27, 'weather_code': 116, 'weather_icons': ['https://cdn.worldweatheronline.com/images/wsymbols01_png_64/wsymbol_0002_sunny_intervals.png'], 'weather_descriptions': ['Partly cloudy'], 'astro': {'sunrise': '05:25 AM', 'sunset': '08:31 PM', 'moonrise': '12:49 PM', 'moonset': '12:29 AM', 'moon_phase': 'First Quarter', 'moon_illumination': 40}, 'air_quality': {'co': '135', 'no2': '2.4', 'o3': '104', 'so2': '0.7', 'pm2_5': '3.6', 'pm10': '3.7', 'us-epa-index': '1', 'gb-defra-index': '1'}, 'wind_speed': 11, 'wind_degree': 300, 'wind_dir': 'WNW', 'pressure': 1012, 'precip': 0, 'humidity': 39, 'cloudcover': 50, 'feelslike': 27, 'uv_index': 1, 'visibility': 16, 'is_day': 'yes'}}
