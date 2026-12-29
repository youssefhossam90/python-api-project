
import os
import requests
from dotenv import load_dotenv

# Load the API key from the .env file
load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")


class WeatherData:
    def __init__(self, city, country, temperature, feels_like, humidity, description):
        self.city = city
        self.country = country
        self.temperature = temperature
        self.feels_like = feels_like
        self.humidity = humidity
        self.description = description

    def display(self):
        print("\n--- Weather Report ---")
        print(f"City: {self.city}, {self.country}")
        print(f"Temperature: {self.temperature} °C")
        print(f"Feels like: {self.feels_like} °C")
        print(f"Humidity: {self.humidity}%")
        print(f"Conditions: {self.description}")
        print("----------------------")


def get_weather(city):
    if not API_KEY:
        print("Error: API key was not found in the .env file.")
        return

    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(url, params=params, timeout=15)
        response.raise_for_status()
        data = response.json()

        weather = WeatherData(
            city=data["name"],
            country=data["sys"]["country"],
            temperature=data["main"]["temp"],
            feels_like=data["main"]["feels_like"],
            humidity=data["main"]["humidity"],
            description=data["weather"][0]["description"]
        )

        weather.display()

    except requests.exceptions.HTTPError as error:
        if response.status_code == 401:
            print("Error: API key is invalid or not activated yet.")
        elif response.status_code == 404:
            print("Error: City not found.")
        else:
            print(f"HTTP error: {error}")

    except requests.exceptions.RequestException as error:
        print(f"Connection error: {error}")

    except (KeyError, ValueError, IndexError) as error:
        print(f"Could not read the weather data: {error}")


if __name__ == "__main__":
    get_weather("Cairo,EG")

