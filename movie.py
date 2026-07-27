import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OMDB_API_KEY")


def search_movie(title):
    url = "https://www.omdbapi.com/"

    params = {
        "apikey": API_KEY,
        "t": title
    }

    response = requests.get(url, params=params)

    data = response.json()

    if data["Response"] == "True":
        print("\nMovie Information")
        print("-------------------")
        print("Title:", data["Title"])
        print("Year:", data["Year"])
        print("Genre:", data["Genre"])
        print("Director:", data["Director"])
        print("IMDb Rating:", data["imdbRating"])

    else:
        print("\nMovie not found!")