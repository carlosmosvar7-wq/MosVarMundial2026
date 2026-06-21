import os
import requests

from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv(
    "API_FOOTBALL_KEY"
)
print(API_KEY)

BASE_URL = (
    "https://v3.football.api-sports.io"
)


def test_api_connection():

    url = (
        f"{BASE_URL}/leagues"
    )

    headers = {

        "x-apisports-key":
        API_KEY

    }

    response = requests.get(
        url,
        headers=headers
    )

    return response.json()

def get_world_cup():

    url = (
        f"{BASE_URL}/leagues"
    )

    headers = {
        "x-apisports-key": API_KEY
    }

    params = {
        "search": "World Cup"
    }

    response = requests.get(
        url,
        headers=headers,
        params=params
    )

    return response.json()

def get_world_cup_matches():

    url = (
        f"{BASE_URL}/fixtures"
    )

    headers = {
        "x-apisports-key": API_KEY
    }

    params = {

        "league": 1,
        "season": 2026

    }

    response = requests.get(
        url,
        headers=headers,
        params=params
    )

    return response.json()


