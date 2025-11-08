import requests
import time

# OpenWeatherMap API Key and URL
API_KEY = 'your_openweathermap_api_key'
BASE_URL = "http://api.openweathermap.org/data/2.5/weather?"

# Function to fetch weather data
def fetch_weather(city):
    url = f"{BASE_URL}q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url)
    data = response.json()

    if data["cod"] == "404":
        print("City not found.")
    else:
        main = data["main"]
        weather = data["weather"][0]
        print(f"City: {city}")
        print(f"Temperature: {main['temp']}°C")
        print(f"Weather: {weather['description']}")
        print(f"Humidity: {main['humidity']}%")
        print(f"Pressure: {main['pressure']} hPa")
        print(f"Wind Speed: {data['wind']['speed']} m/s\n")

# Function to refresh weather data every 10 seconds
def auto_refresh_weather(city):
    while True:
        fetch_weather(city)
        time.sleep(10)

# Replace 'city_name' with the desired city
city_name = "London"
auto_refresh_weather(city_name)
