# Weather API Python

**Status:** Complete

## Purpose

A Python command-line tool that fetches current weather for any city from the OpenWeatherMap API, parses the JSON response, and prints a formatted report.

## Skills This Project Builds

- Making HTTP API calls with the `requests` library
- Parsing and validating JSON responses
- Error handling for timeouts, bad keys, unknown cities, and rate limits
- Keeping secrets out of code with environment variables and `.env` files

## Setup

1. Get a free API key at [openweathermap.org/api](https://openweathermap.org/api). New keys can take up to 2 hours to activate.
2. Install dependencies:
   ```
   python -m pip install -r requirements.txt
   ```
3. Copy `.env.example` to `.env` and add your key:
   ```
   OPENWEATHER_API_KEY=your_api_key_here
   ```

## Usage

```
python weather.py
python weather.py Seattle
python weather.py "New York"
```

## Sample Output

```
## Sample Output

```
$ python weather.py Seattle

========================================
WEATHER REPORT: Seattle, US
========================================
Conditions : Scattered Clouds
Temperature: 8.4 C (feels like 6.0 C)
Humidity   : 81%
Wind       : 4.1 m/s
========================================
```

Handling an unknown city:

```
$ python weather.py Notarealcityxyz
Error: City 'Notarealcityxyz' was not found. Check the spelling.
```
```

## Error Handling

| Situation | Result |
|---|---|
| Missing API key | Clear message and exit |
| Invalid or inactive key (401) | Message explaining activation delay |
| City not found (404) | Message asking to check spelling |
| Too many requests (429) | Message asking to wait |
| Timeout or no internet | Readable message, no crash |
| Unexpected JSON | Message instead of a traceback |

## Security

The API key is never stored in the code. It is read from the `OPENWEATHER_API_KEY` environment variable, and `.env` is listed in `.gitignore`.

## What I Learned

- **API keys and activation:** a new API key can take time to activate. While waiting I got an "Invalid API key" error, which taught me to handle HTTP status codes (401, 404, 429) with clear messages instead of letting the script crash.
- **Environment variables:** I kept the API key out of the code by reading it from the `OPENWEATHER_API_KEY` environment variable and a local `.env` file. The `.env` file is listed in `.gitignore`, so the key never reaches GitHub, and `.env.example` shows others what to set.
- **Working with JSON:** I learned to navigate nested JSON from a REST API and pull out only the fields I need, with a check for missing fields.
- **Error handling:** I handled timeouts, connection failures, invalid keys, unknown cities, rate limits, and bad responses, then tested them on purpose (a wrong city, a missing key, and a wrong key).
- **Running Python from the command line:** I practiced PowerShell, installing dependencies with `pip` and `requirements.txt`, and passing arguments such as a city name to a script.
## Future Improvements

- Add a 5-day forecast
- Support Fahrenheit with a command-line flag
- Add unit tests with mocked API responses
