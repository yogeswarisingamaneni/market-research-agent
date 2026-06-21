import requests
from dotenv import load_dotenv
import os

load_dotenv()

SERPAPI_KEY = os.getenv("SERPAPI_KEY")

def google_search(query):

    url = "https://serpapi.com/search"

    params = {
        "q": query,
        "api_key": SERPAPI_KEY
    }

    response = requests.get(url, params=params)

    return response.json()