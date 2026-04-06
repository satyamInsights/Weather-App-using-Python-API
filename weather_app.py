import requests
import json
import streamlit as st
from datetime import datetime

API_KEY = "5c0f95e99820ac60c9cdf18670439dc8"

def get_weather(city, state):
    # Current weather API
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city},{state},IN&appid={API_KEY}"
    response = requests.get(url)
    data = response.json()

    if data['cod'] != 200:
        st.error(f"Error: {data['message']}")
        return

    # Extract main weather info
    weather_description = data['weather'][0]['description']                    #python -m streamlit run weather_app.py
    temperature = round(data['main']['temp'] - 273.15, 2)
    humidity = data['main']['humidity']
    pressure = data['main']['pressure']
    wind_speed = data['wind']['speed']
    wind_deg = data['wind'].get('deg', 'N/A')

    # Sunrise & Sunset (convert from UNIX timestamp)
    sunrise = datetime.fromtimestamp(data['sys']['sunrise']).strftime('%H:%M:%S')
    sunset = datetime.fromtimestamp(data['sys']['sunset']).strftime('%H:%M:%S')

    # Precipitation (rain/snow)
    rain = data.get('rain', {}).get('1h', 0)
    snow = data.get('snow', {}).get('1h', 0)

    # Coordinates for AQI & UV
    lat = data['coord']['lat']
    lon = data['coord']['lon']

    # AQI API
    aqi_url = f"http://api.openweathermap.org/data/2.5/air_pollution?lat={lat}&lon={lon}&appid={API_KEY}"
    aqi_data = requests.get(aqi_url).json()
    aqi = aqi_data['list'][0]['main']['aqi']
    aqi_levels = {1: "Good", 2: "Fair", 3: "Moderate", 4: "Poor", 5: "Very Poor"}
    aqi_status = aqi_levels.get(aqi, "Unknown")

    # UV Index API
    uv_url = f"http://api.openweathermap.org/data/2.5/uvi?lat={lat}&lon={lon}&appid={API_KEY}"
    uv_data = requests.get(uv_url).json()
    uv_index = uv_data.get('value', 'N/A')

    # Forecast (5-day/3-hour)
    forecast_url = f"http://api.openweathermap.org/data/2.5/forecast?q={city},{state},IN&appid={API_KEY}"
    forecast_data = requests.get(forecast_url).json()

    # Show results
    st.subheader(f"🌍 Weather in {city}, {state}")
    st.write(f"Condition: {weather_description}")
    st.write(f"Temperature: {temperature}°C")
    st.write(f"Humidity: {humidity}%")
    st.write(f"Pressure: {pressure} hPa")
    st.write(f"Wind: {wind_speed} m/s, Direction: {wind_deg}°")
    st.write(f"Sunrise: {sunrise}, Sunset: {sunset}")
    st.write(f"Precipitation (Rain): {rain} mm, Snow: {snow} mm")
    st.write(f"AQI: {aqi} ({aqi_status})")
    st.write(f"UV Index: {uv_index}")

    st.subheader("📅 Forecast (Next 5 Days)")
    for item in forecast_data['list'][:5]:
        dt = datetime.fromtimestamp(item['dt']).strftime('%d-%m %H:%M')
        temp = round(item['main']['temp'] - 273.15, 2)
        desc = item['weather'][0]['description']
        st.write(f"{dt}: {temp}°C, {desc}")

# Streamlit UI
st.header("Complete Weather Dashboard 🌦️")
city = st.text_input("Enter city name")
state = st.text_input("Enter state code (e.g., PB for Punjab, DL for Delhi)")

if st.button("Get Weather"):
    if city and state:
        get_weather(city, state)
    else:
        st.warning("Please enter both city and state code.")