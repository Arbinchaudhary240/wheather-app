import os
import requests
from dotenv import load_dotenv

load_dotenv()

city= input("Enter city name: ")

api_key = os.getenv("OPENWEATHER_API_KEY")

url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

responce = requests.get(url)
data = responce.json()

if data["cod"] == 200:
    print(f"🌤 City: {data['name']}")
    print(f"Temperature: {data['main']['temp']}°C")
    print(f"Weather: {data['weather'][0]['description']}")
else:
    print("City not found!")