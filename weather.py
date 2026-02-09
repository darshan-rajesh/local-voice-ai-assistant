import requests

def get_weather():
    lat = 12.931412272146193
    lon = 77.50399542734527

    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
    data = requests.get(url).json()

    temp = data["current_weather"]["temperature"]
    wind = data["current_weather"]["windspeed"]
    code = data["current_weather"]["weathercode"]

    return f"The current temperature is {temp}°C with wind speed of {wind} km per hour."
