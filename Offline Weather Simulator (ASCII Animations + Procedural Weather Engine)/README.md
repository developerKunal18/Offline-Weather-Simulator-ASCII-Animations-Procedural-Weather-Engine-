# Offline Weather Simulator

A real-time weather display application for Kalyan, Maharashtra that fetches and shows current weather conditions with a live updating interface.

## Features

- **Live Weather Updates**: Displays current temperature, humidity, and weather conditions
- **Auto-Refresh**: Updates every 10 seconds
- **ASCII Art**: Weather icons for visual representation
- **Location Set**: Fixed to Kalyan, Maharashtra (19.2403°N, 73.1305°E)
- **Beautiful UI**: Box-styled console output with organized information

## Requirements

- Python 3.x
- `requests` library

## Installation

Install required dependencies:
```bash
pip install requests
```

## Usage

Run the script:
```bash
python offline_weather_simulator.py
```

The application will display:
- Current time
- Weather condition with icon
- Temperature in Celsius
- Humidity percentage

Press `CTRL + C` to exit the application.

## Weather Icons

- ☀️ Clear
- ☁️ Cloudy
- 💧 Rain
- ⚡ Storm
- ❄️ Snow
- ▒▒▒ Fog

## API Used

- **Open-Meteo API**: Free weather data provider (no API key required)
- Updates every 10 seconds with the latest weather information

## Notes

- Location is set to Kalyan, Maharashtra
- No internet connection required after initial API call
- Works on Windows, macOS, and Linux
