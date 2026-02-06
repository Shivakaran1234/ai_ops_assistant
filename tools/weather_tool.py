import os
import requests

class WeatherTool:
    _cache = {}  # Simple cache

    @staticmethod
    def get_weather(city, units="metric"):
        cache_key = f"{city}_{units}"
        if cache_key in WeatherTool._cache:
            return WeatherTool._cache[cache_key]
        
        api_key = os.getenv("OPENWEATHER_API_KEY")
        url = "https://api.openweathermap.org/data/2.5/weather"

        params = {
            "q": city,
            "appid": api_key,
            "units": units
        }

        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()

        data = response.json()
        result = {
            "city": city,
            "temperature": data["main"]["temp"],
            "condition": data["weather"][0]["description"],
            "units": "Celsius" if units == "metric" else "Fahrenheit"
        }
        WeatherTool._cache[cache_key] = result
        return result
