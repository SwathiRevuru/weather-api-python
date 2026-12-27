import os
import sys

import requests
from dotenv import load_dotenv

load_dotenv()

API_URL = "https://api.openweathermap.org/data/2.5/weather"

api_key = os.environ.get("OPENWEATHER_API_KEY")
city = " ".join(sys.argv[1:]) or "London"

response = requests.get(API_URL, params={"q": city, "appid": api_key, "units": "metric"})
print(response.json())
