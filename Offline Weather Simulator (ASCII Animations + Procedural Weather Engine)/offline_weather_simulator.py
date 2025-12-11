import os
import time
from datetime import datetime
import requests

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def get_location():
    # Kalyan, Maharashtra coordinates
    return 19.2403, 73.1305

def get_weather(lat, lon):
    try:
        url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,relative_humidity_2m,weather_code,is_day"
        response = requests.get(url).json()
        return response["current"]
    except:
        return None

def weather_code_to_text(code, is_day):
    codes = {
        0: "Clear", 1: "Cloudy", 2: "Cloudy", 3: "Cloudy",
        45: "Fog", 48: "Fog", 51: "Rain", 53: "Rain", 55: "Rain",
        61: "Rain", 63: "Rain", 65: "Rain", 71: "Snow", 73: "Snow",
        75: "Snow", 77: "Snow", 80: "Rain", 81: "Rain", 82: "Rain",
        85: "Snow", 86: "Snow", 95: "Storm", 96: "Storm", 99: "Storm"
    }
    return codes.get(code, "Unknown")

def ascii_art(weather_text):
    animations = {
        "Clear": "☀️", "Cloudy": "☁️", "Rain": "💧",
        "Storm": "⚡", "Snow": "❄️", "Fog": "▒▒▒"
    }
    return animations.get(weather_text, "?")

def draw_box(lines):
    width = max(len(line) for line in lines) + 4
    print("┌" + "─" * width + "┐")
    for line in lines:
        print("│ " + line.ljust(width) + " │")
    print("└" + "─" * width + "┘")

def main():
    lat, lon = get_location()
    
    while True:
        clear()
        weather_data = get_weather(lat, lon)
        
        if weather_data:
            temp = weather_data["temperature_2m"]
            humidity = weather_data["relative_humidity_2m"]
            weather_text = weather_code_to_text(weather_data["weather_code"], weather_data["is_day"])
            icon = ascii_art(weather_text)
        else:
            temp, humidity, weather_text, icon = "N/A", "N/A", "N/A", "?"
        
        current_time = datetime.now().strftime("%H:%M:%S")
        
        lines = [
            "LIVE WEATHER SIMULATOR",
            f"Time: {current_time}",
            "",
            f"{icon}  {weather_text}",
            f"Temperature: {temp}°C",
            f"Humidity: {humidity}%",
            "",
            "Press CTRL + C to exit."
        ]
        
        draw_box(lines)
        time.sleep(10)

if __name__ == "__main__":
    main()
