import requests
from datetime import datetime

# ----------------- CONFIG -----------------
API_KEY = "YOUR OWN API KEY!!!"
WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"
FORECAST_URL = "https://api.openweathermap.org/data/2.5/forecast"

# ----------------- HELPERS -----------------
def unit_symbol(units):
    return "°C" if units == "metric" else "°F" if units == "imperial" else "K"

# ----------------- WEATHER -----------------
def get_weather(city, units="metric", lang="en"):
    try:
        url = f"{WEATHER_URL}?q={city}&appid={API_KEY}&units={units}&lang={lang}"
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()

        city_name = data["name"]
        temp = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        humidity = data["main"]["humidity"]
        weather = data["weather"][0]["description"]

        symbol = unit_symbol(units)
        print(f"\n🌍 City: {city_name}")
        print(f"🌡️ Temperature: {temp}{symbol} (feels like {feels_like}{symbol})")
        print(f"💧 Humidity: {humidity}%")
        print(f"☁️ Weather: {weather}\n")

    except requests.exceptions.RequestException as e:
        print("❌ Network/API error:", e)
    except KeyError:
        print("❌ Could not fetch weather. Check your API key or city name.")

# ----------------- FORECAST -----------------
def get_forecast(city, units="metric", lang="en"):
    try:
        url = f"{FORECAST_URL}?q={city}&appid={API_KEY}&units={units}&lang={lang}"
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()

        print("\n📅 5-Day Forecast (12:00 each day):\n")
        for entry in data["list"]:
            if "12:00:00" in entry["dt_txt"]:
                date_time_str = entry["dt_txt"]
                temp = entry["main"]["temp"]
                feels_like = entry["main"]["feels_like"]
                humidity = entry["main"]["humidity"]
                weather = entry["weather"][0]["description"]

                symbol = unit_symbol(units)
                print(f"📅 {date_time_str}")
                print(f"🌡️ Temp: {temp}{symbol} (feels like {feels_like}{symbol})")
                print(f"☁️ Weather: {weather}")
                print(f"💧 Humidity: {humidity}%\n")

    except requests.exceptions.RequestException as e:
        print("❌ Network/API error:", e)
    except KeyError:
        print("❌ Could not fetch forecast. Check your API key or city name.")

# ----------------- MAIN -----------------
def main():
    city = input("Enter city name: ")

    # --- Units selection ---
    while True:
        unit_choice = input("Choose units (C/F/K): ").strip().upper()
        if unit_choice in ["C", "F", "K"]:
            break
        print("❌ Invalid choice, please enter C, F, or K.")

    units = "metric" if unit_choice == "C" else "imperial" if unit_choice == "F" else "standard"

    # --- Language selection ---
    print("Choose language: en - English | de - German | fr - French | fa - Farsi | es - Spanish")
    lang = input("Language code: ").strip().lower() or "en"

    # --- Show current weather ---
    get_weather(city, units, lang)

    # --- Forecast prompt ---
    while True:
        show_forecast = input("Do you want the 5-day forecast? (y/n): ").strip().lower()
        if show_forecast in ["y", "n"]:
            break
        print("❌ Invalid input, enter y or n.")

    if show_forecast == "y":
        get_forecast(city, units, lang)

if __name__ == "__main__":
    main()
