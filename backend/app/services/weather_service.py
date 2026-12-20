

import requests


def get_weather(latitude: float, longitude: float):

    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m",
        "timezone": "auto"
    }

    try:
        response = requests.get(
            url,
            params=params,
            timeout=10
        )

        response.raise_for_status()

        data = response.json()

        return {
            "temperature": data["current"]["temperature_2m"],
            "unit": data["current_units"]["temperature_2m"],
            "source": "Open-Meteo"
        }

    except requests.RequestException:
        return {
            "temperature": None,
            "unit": None,
            "source": "Open-Meteo",
            "error": "Weather service unavailable"
        }
