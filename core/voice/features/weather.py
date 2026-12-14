
import requests


class Weather:

    def __init__(self):
        self.geocoding_url = (
            "https://geocoding-api.open-meteo.com/v1/search"
        )

        self.weather_url = (
            "https://api.open-meteo.com/v1/forecast"
        )

    def get_weather(self, city):

        try:
            # Find city coordinates
            geo_response = requests.get(
                self.geocoding_url,
                params={
                    "name": city,
                    "count": 1,
                    "language": "en",
                    "format": "json"
                },
                timeout=10
            )

            geo_response.raise_for_status()
            geo_data = geo_response.json()

            results = geo_data.get("results", [])

            if not results:
                return "City nahi mili. City ka naam check karein."

            location = results[0]

            latitude = location["latitude"]
            longitude = location["longitude"]

            city_name = location["name"]
            country = location.get("country", "")

            # Get current weather
            weather_response = requests.get(
                self.weather_url,
                params={
                    "latitude": latitude,
                    "longitude": longitude,
                    "current": (
                        "temperature_2m,"
                        "relative_humidity_2m,"
                        "apparent_temperature,"
                        "precipitation,"
                        "weather_code,"
                        "wind_speed_10m"
                    ),
                    "timezone": "auto"
                },
                timeout=10
            )

            weather_response.raise_for_status()

            weather_data = weather_response.json()
            current = weather_data.get("current", {})

            temperature = current.get("temperature_2m")
            feels_like = current.get("apparent_temperature")
            humidity = current.get("relative_humidity_2m")
            wind = current.get("wind_speed_10m")
            code = current.get("weather_code")

            condition = self.get_condition(code)

            return (
                f"Weather in {city_name}, {country}\n"
                f"Condition: {condition}\n"
                f"Temperature: {temperature}°C\n"
                f"Feels Like: {feels_like}°C\n"
                f"Humidity: {humidity}%\n"
                f"Wind Speed: {wind} km/h"
            )

        except requests.RequestException:
            return "Weather service abhi available nahi hai."

        except Exception as error:
            return f"Weather Error: {error}"

    def get_condition(self, code):

        conditions = {
            0: "Clear Sky",
            1: "Mostly Clear",
            2: "Partly Cloudy",
            3: "Cloudy",
            45: "Foggy",
            48: "Foggy",
            51: "Light Drizzle",
            53: "Drizzle",
            55: "Heavy Drizzle",
            61: "Light Rain",
            63: "Moderate Rain",
            65: "Heavy Rain",
            71: "Light Snow",
            73: "Snow",
            75: "Heavy Snow",
            80: "Rain Showers",
            81: "Moderate Rain Showers",
            82: "Heavy Rain Showers",
            95: "Thunderstorm",
            96: "Thunderstorm with Hail",
            99: "Heavy Thunderstorm"
        }

        return conditions.get(code, "Unknown Condition")
