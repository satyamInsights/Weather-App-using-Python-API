import requests
import json
import streamlit as st

def get_weather(city, state):
    api_key = "5c0f95e99820ac60c9cdf18670439dc8"
    # city और state दोनों को query में डालो
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city},{state},IN&appid={api_key}"
    # ↑ यहाँ ,IN डालने का मतलब है country code (India). अगर US है तो ,US लिखो।

    try:
        response = requests.get(url)
        response.raise_for_status()
    except requests.exceptions.HTTPError as err:
        st.error(f"Error: {err}")
        return
    
    try:
        data = response.json()
        if data['cod'] != 200:
            st.error(f"Error: {data['message']}")
            return
    except json.JSONDecodeError as err:
        st.error(f"Error: Failed to parse response JSON - {err}")
        return
        
    # Extract relevant weather information
    weather_description = data['weather'][0]['description']
    temperature = data['main']['temp']
    humidity = data['main']['humidity']
    pressure = data['main']['pressure']
    
    # Convert temperature from Kelvin to Celsius
    temperature = round(temperature - 273.15, 2)
    
    # Show the weather forecast
    st.write(f"Weather in {city}, {state}: {weather_description}")
    st.write(f"Temperature: {temperature}°C")
    st.write(f"Humidity: {humidity}")
    st.write(f"Pressure: {pressure}")

# Streamlit UI
st.header("Check the current weather")
st.image("https://images.theconversation.com/files/442675/original/file-20220126-17-1i0g402.jpg?ixlib=rb-1.1.0&q=45&auto=format&w=1356&h=668&fit=crop")

city = st.text_input("Enter city name")
state = st.text_input("Enter state code (e.g., PB for Punjab, DL for Delhi)")

if st.button("Get Weather"):
    if city and state:
        get_weather(city, state)
    else:
        st.warning("Please enter both city and state code.")