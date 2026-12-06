import requests
import json

url = "https://wttr.in/Dhaka?format=j1"

try:
    response = requests.get(url, timeout=20)
    response.raise_for_status()
    data = json.loads(response.text)

    city = data["nearest_area"][0]["areaName"][0]["value"]
    current = data["current_condition"][0]
    temperature = current["temp_C"]
    weather = current["weatherDesc"][0]["value"]
    humidity = current["humidity"]
    wind_speed = current["windspeedKmph"]

    print("Weather Information")
    print(f"City: {city}")
    print(f"Temperature: {temperature}°C")
    print(f"Weather: {weather}")
    print(f"Humidity: {humidity}%")
    print(f"Wind Speed: {wind_speed} km/h")

except requests.exceptions.RequestException as error:
    print(f"Could not retrieve weather information: {error}")
except (ValueError, KeyError, IndexError, TypeError):
    print("Could not read the weather data.")
