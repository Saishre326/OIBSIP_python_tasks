☁️ Weather App in Python

This is a simple command-line Weather Application built using Python and the OpenWeatherMap API.
It allows users to enter any city name and get real-time weather information such as temperature, humidity, and weather condition.

🌦️ Features
Fetch real-time weather data
Shows:
🌡️ Temperature
💧 Humidity
☁️ Weather condition
Error handling (invalid city names)
Easy to use command-line interface

Tech Stack
Python

Libraries Used:
requests → for API calls

API Used:
OpenWeatherMap (https://openweathermap.org/)

📂 Project Structure
📁 Weather App
 ├── weather.py
 └── README.md

🔧 Setup Instructions
Step 1: Install required library
Run this in your terminal:
pip install requests

Step 2: Add your API Key

Inside weather.py, update this line with your API key:
API_KEY = "your_api_key_here"

Step 3: Run the Application
python weather.py

📝 Sample Output
=== WEATHER APP ===
Enter city name: Bhubaneswar

Weather in Bhubaneswar:
Temperature: 30°C
Humidity: 75%
Condition: Scattered Clouds


❗ Common Errors & Fixes
1️⃣ City Not Found
If you see:
City not found. Please try again.

