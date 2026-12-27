#!/usr/bin/env python3
"""Fetch current weather for a city from the OpenWeatherMap API.

The API key is read from the OPENWEATHER_API_KEY environment variable
(or from a local .env file), so it never appears in the code.
"""

import os
import sys

import requests

try:
    from dotenv import load_dotenv
    load_dotenv()  # loads variables from a .env file if one exists
except ImportError:
    pass  # python-dotenv is optional; real environment variables still work

API_URL = "https://api.openweathermap.org/data/2.5/weather"
TIMEOUT_SECONDS = 10


def get_api_key():
    """Read the API key from the environment or exit with a helpful message."""
    key = os.environ.get("OPENWEATHER_API_KEY", "").strip()
    if not key:
        print("Error: OPENWEATHER_API_KEY is not set.")
        print("Set it in your environment or create a .env file (see README).")
        sys.exit(1)
    return key


def fetch_weather(city, api_key):
    """Call the API and return the parsed JSON, or raise a readable error."""
    params = {"q": city, "appid": api_key, "units": "metric"}
    try:
        response = requests.get(API_URL, params=params, timeout=TIMEOUT_SECONDS)
    except requests.exceptions.Timeout:
        raise RuntimeError("The request timed out. Try again in a moment.")
    except requests.exceptions.ConnectionError:
        raise RuntimeError("Could not connect. Check your internet connection.")

    if response.status_code == 401:
        raise RuntimeError(
            "Invalid API key. New keys can take up to 2 hours to activate."
        )
    if response.status_code == 404:
        raise RuntimeError(f"City '{city}' was not found. Check the spelling.")
    if response.status_code == 429:
        raise RuntimeError("Too many requests. Wait a minute and try again.")
    if not response.ok:
        raise RuntimeError(f"API error (status {response.status_code}).")

    try:
        return response.json()
    except ValueError:
        raise RuntimeError("The API returned data that is not valid JSON.")


def parse_weather(data):
    """Pull the fields we need out of the JSON response."""
    try:
        return {
            "city": data["name"],
            "country": data["sys"]["country"],
            "temp_c": data["main"]["temp"],
            "feels_like_c": data["main"]["feels_like"],
            "humidity": data["main"]["humidity"],
            "wind_ms": data["wind"]["speed"],
            "description": data["weather"][0]["description"],
        }
    except (KeyError, IndexError, TypeError):
        raise RuntimeError("The API response was missing expected fields.")


def print_report(w):
    line = "=" * 40
    print(line)
    print(f"WEATHER REPORT: {w['city']}, {w['country']}")
    print(line)
    print(f"Conditions : {w['description'].title()}")
    print(f"Temperature: {w['temp_c']:.1f} C (feels like {w['feels_like_c']:.1f} C)")
    print(f"Humidity   : {w['humidity']}%")
    print(f"Wind       : {w['wind_ms']:.1f} m/s")
    print(line)


def main():
    city = " ".join(sys.argv[1:]).strip() or "London"
    api_key = get_api_key()
    try:
        data = fetch_weather(city, api_key)
        print_report(parse_weather(data))
    except RuntimeError as err:
        print(f"Error: {err}")
        sys.exit(1)


if __name__ == "__main__":
    main()
