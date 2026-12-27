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
(paste your real output here)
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

- (add one or two real lessons from building this)

## Future Improvements

- Add a 5-day forecast
- Support Fahrenheit with a command-line flag
- Add unit tests with mocked API responses
