import streamlit as st
import requests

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
        return f"🌍 {city_name}\n🌡️ {temp}{symbol} (feels like {feels_like}{symbol})\n💧 Humidity: {humidity}%\n☁️ Weather: {weather}"

    except requests.exceptions.RequestException as e:
        return f"❌ Network/API error: {e}"
    except KeyError:
        return "❌ Could not fetch weather. Check your API key or city name."

# ----------------- FORECAST -----------------
def get_forecast(city, units="metric", lang="en"):
    try:
        url = f"{FORECAST_URL}?q={city}&appid={API_KEY}&units={units}&lang={lang}"
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()

        forecast_list = []
        for entry in data["list"]:
            if "12:00:00" in entry["dt_txt"]:
                date_time_str = entry["dt_txt"]
                temp = entry["main"]["temp"]
                feels_like = entry["main"]["feels_like"]
                humidity = entry["main"]["humidity"]
                weather = entry["weather"][0]["description"]

                symbol = unit_symbol(units)
                forecast_list.append(
                    f"📅 {date_time_str}\n🌡️ Temp: {temp}{symbol} (feels like {feels_like}{symbol})\n☁️ Weather: {weather}\n💧 Humidity: {humidity}%\n"
                )
        return forecast_list

    except requests.exceptions.RequestException as e:
        return [f"❌ Network/API error: {e}"]
    except KeyError:
        return ["❌ Could not fetch forecast. Check your API key or city name."]

# ----------------- STREAMLIT APP -----------------
st.title("🌦 Weather App")

city = st.text_input("Enter city name:")

units_choice = st.selectbox("Choose units:", ["Celsius", "Fahrenheit", "Kelvin"])
units = "metric" if units_choice == "Celsius" else "imperial" if units_choice == "Fahrenheit" else "standard"

lang = st.selectbox("Choose language:", ["en", "de", "fr", "fa", "es"])

forecast_option = st.checkbox("Show 5-day forecast?")

if city:
    st.subheader("Current Weather")
    st.text(get_weather(city, units, lang))

    if forecast_option:
        st.subheader("5-Day Forecast")
        forecast_data = get_forecast(city, units, lang)
        for day in forecast_data:
            st.text(day)
