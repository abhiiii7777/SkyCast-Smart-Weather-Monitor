
import os
import json
import time
import requests

from datetime import datetime
from collections import defaultdict
from dotenv import load_dotenv


# =============== SKYCAST SETTINGS ===============

load_dotenv()

API_KEY = os.getenv("OPENWEATHER_KEY", "").strip()

CURRENT_URL = "https://api.openweathermap.org/data/2.5/weather"
FORECAST_URL = "https://api.openweathermap.org/data/2.5/forecast"

HISTORY_FILE = "weather_history.json"
CACHE_DURATION = 600
REQUEST_TIMEOUT = 10

weather_cache = {}


# =============== API CONNECTION ===============

def fetch_api_data(url, city):

    if not API_KEY:
        print("[ERROR] API key missing. Check your .env file.")
        return None

    parameters = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(
            url,
            params=parameters,
            timeout=REQUEST_TIMEOUT
        )

        if response.status_code == 401:
            print("[ERROR] Invalid API key or key not activated.")
            return None

        if response.status_code == 404:
            print("[ERROR] City not found. Check the spelling.")
            return None

        if response.status_code == 429:
            print("[ERROR] API request limit reached.")
            return None

        response.raise_for_status()
        return response.json()

    except requests.exceptions.Timeout:
        print("[ERROR] Request timed out. Try again.")

    except requests.exceptions.ConnectionError:
        print("[ERROR] No internet connection.")

    except requests.exceptions.RequestException as error:
        print(f"[ERROR] API connection failed: {error}")

    except ValueError:
        print("[ERROR] Invalid response received from the server.")

    return None


# =============== WEATHER DATA MANAGER ===============

def get_weather_report(city):

    cache_key = city.lower()

    # Reuse recent results for ten minutes
    if cache_key in weather_cache:

        saved_time, saved_data = weather_cache[cache_key]

        if time.time() - saved_time < CACHE_DURATION:
            print("[INFO] Using recently cached weather data.")
            return saved_data

    print("[INFO] Connecting to OpenWeather...")

    current = fetch_api_data(CURRENT_URL, city)

    if current is None:
        return None

    forecast = fetch_api_data(FORECAST_URL, city)

    if forecast is None:
        return None

    report = {
        "current": current,
        "forecast": forecast
    }

    weather_cache[cache_key] = (time.time(), report)

    save_weather_history(current)

    return report


# =============== SAVE SEARCH HISTORY ===============

def save_weather_history(data):

    record = {
        "city": data.get("name", "Unknown"),
        "temperature": data.get("main", {}).get("temp"),
        "condition": (
            data.get("weather", [{}])[0].get("description", "Unknown")
        ),
        "checked_at": datetime.now().astimezone().isoformat()
    }

    history = []

    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            history = json.load(file)

        if not isinstance(history, list):
            history = []

    except (FileNotFoundError, json.JSONDecodeError):
        history = []

    history.append(record)

    # Keep only the latest 50 searches
    history = history[-50:]

    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=4, ensure_ascii=False)


# =============== CURRENT WEATHER DISPLAY ===============

def display_current_weather(data):

    main = data.get("main", {})
    wind = data.get("wind", {})
    weather = data.get("weather", [{}])[0]

    print("\n" + "=" * 52)
    print("                 CURRENT WEATHER")
    print("=" * 52)

    print(f"City          : {data.get('name', 'Unknown')}")
    print(f"Country       : {data.get('sys', {}).get('country', 'N/A')}")
    print(f"Temperature   : {main.get('temp', 'N/A')} °C")
    print(f"Feels Like    : {main.get('feels_like', 'N/A')} °C")
    print(f"Humidity      : {main.get('humidity', 'N/A')}%")
    print(f"Wind Speed    : {wind.get('speed', 'N/A')} m/s")
    print(f"Condition     : {weather.get('description', 'N/A').title()}")

    print("=" * 52)


# =============== FIVE-DAY FORECAST ===============

def create_daily_forecast(data):

    grouped_days = defaultdict(list)

    for item in data.get("list", []):

        date = item.get("dt_txt", "").split(" ")[0]

        if date:
            grouped_days[date].append(item)

    daily_results = []

    for date, entries in sorted(grouped_days.items()):

        # Prefer the forecast closest to noon
        selected = min(
            entries,
            key=lambda item: abs(
                int(item.get("dt_txt", "00:00")[-8:-6]) - 12
            )
        )

        main = selected.get("main", {})
        weather = selected.get("weather", [{}])[0]

        daily_results.append({
            "date": date,
            "temperature": main.get("temp", "N/A"),
            "description": weather.get("description", "N/A")
        })

    return daily_results[:5]


def display_forecast(data):

    forecast_days = create_daily_forecast(data)

    print("\n" + "=" * 68)
    print("                    FIVE-DAY FORECAST")
    print("=" * 68)

    print(f"{'DATE':<16}{'TEMP (°C)':<17}{'CONDITION'}")
    print("-" * 68)

    for day in forecast_days:

        print(
            f"{day['date']:<16}"
            f"{str(day['temperature']):<17}"
            f"{day['description'].title()}"
        )

    print("=" * 68)


# =============== MAIN APPLICATION ===============

def main():

    print("\n" + "*" * 52)
    print("             SKYCAST WEATHER MONITOR")
    print("           Live Weather & Forecast System")
    print("*" * 52)

    if not API_KEY:
        print("\nAPI key not found.")
        print("Add OPENWEATHER_KEY to your .env file.")
        return

    print("\nEnter a city name to check its weather.")
    print("Press ENTER without a city name to exit.")

    while True:

        city = input("\nEnter city: ").strip()

        if not city:
            print("\nThank you for using SkyCast!")
            break

        report = get_weather_report(city)

        if report:

            display_current_weather(report["current"])
            display_forecast(report["forecast"])

            print("\n[INFO] Weather report generated successfully.")

    print("\nSkyCast session ended.")


if __name__ == "__main__":
    main()
