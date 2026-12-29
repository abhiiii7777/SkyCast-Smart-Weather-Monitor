# SkyCast – Smart Weather Monitor

SkyCast is a Python-based weather monitoring application that retrieves real-time weather information using the OpenWeather API.

The application allows users to search for different cities and view current weather conditions along with a five-day forecast.

## Features

- Real-time weather information.
- City-based weather search.
- Temperature and feels-like temperature.
- Humidity and wind speed.
- Weather condition descriptions.
- Five-day weather forecast.
- API error and network failure handling.
- Secure API key management using environment variables.
- Weather search history stored in JSON.
- Ten-minute caching to reduce repeated API requests.

## Technologies Used

- Python
- OpenWeather API
- Requests
- Python-dotenv
- JSON
- DateTime

## Project Structure

```text
SkyCast/
│
├── weather_app.py
├── .env
├── .gitignore
├── requirements.txt
├── README.md
└── weather_history.json
```

## Installation

1. Install Python on your system.

2. Install the required packages:

```bash
py -m pip install -r requirements.txt
```

3. Create an account at https://openweathermap.org/

4. Generate an API key.

5. Create a `.env` file and add:

```env
OPENWEATHER_KEY=your_api_key_here
```

6. Run the application:

```bash
py weather_app.py
```

## API Information

This project uses two OpenWeather API endpoints:

- Current Weather API: Retrieves live weather conditions.
- 5 Day / 3 Hour Forecast API: Provides forecast information for upcoming days.

Website: https://openweathermap.org/api

## Error Handling

The application handles:

- Invalid city names.
- Missing API keys.
- API authentication errors.
- Internet connection problems.
- Request timeouts.
- API request limits.

## Data Storage

Weather search information is stored in `weather_history.json`, including city name, temperature, weather condition and search timestamp.

## API Key Security

The API key is stored in a local `.env` file and loaded using Python-dotenv. The `.env` file is excluded from GitHub through `.gitignore` to prevent accidental exposure.

## Testing

The application is tested with multiple cities, including Mumbai, Pune, Delhi, London and Dubai. Invalid city names are also tested to verify error handling.

## Learning Outcomes

- Understanding API integration with Python.
- Working with JSON responses.
- Managing environment variables.
- Handling API and network errors.
- Processing weather forecast data.
- Saving application history.

---

**Project Name:** SkyCast – Smart Weather Monitor  
**Language:** Python  
**Project Type:** API Integration  
**Purpose:** Python Programming Internship Project