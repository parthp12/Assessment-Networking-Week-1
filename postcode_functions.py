"""Functions that interact with the Postcode API."""

import requests as req
import os
import json

CACHE_FILE = "./postcode_cache.json"
BASE_URL = "https://api.postcodes.io/postcodes"


def load_cache() -> dict:
    """Loads the cache from a file and converts it from JSON to a dictionary."""
    # This function is used in Task 3, you can ignore it for now.
    if not os.path.exists(CACHE_FILE):
        return {}
    with open(CACHE_FILE, 'r', encoding='utf-8') as file:
        data = json.load(file)
        return data


def save_cache(cache: dict):
    """Saves the cache to a file as JSON"""
    with open(CACHE_FILE, 'w', encoding='utf-8') as file:
        json.dump(cache, file, indent=4)


def get_result(response):
    '''Called each time an api is called and raises error'''
    if response.status_code != 200:
        raise req.RequestException("Unable to access API.")
    return response.json()["result"]


def validate_postcode(postcode: str) -> bool:
    '''Checks if a postcode is valid by checking cache or api'''
    if not isinstance(postcode, str):
        raise TypeError("Function expects a string.")

    cache = load_cache()
    if postcode in cache and 'valid' in cache[postcode]:
        return cache[postcode]['valid']
    response = req.get(f"{BASE_URL}/{postcode}/validate", timeout=10)

    valid_result = get_result(response)

    entry = cache.get(postcode, {})
    entry['valid'] = valid_result
    cache[postcode] = entry
    save_cache(cache)

    return valid_result


def get_postcode_for_location(lat: float, long: float) -> str:
    if not isinstance(lat, float) or not isinstance(long, float):
        raise TypeError("Function expects two floats.")
    response = req.get(BASE_URL, params={'lon': long, 'lat': lat}, timeout=10)
    result = get_result(response)

    if not result:
        raise ValueError("No relevant postcode found.")
    return result[0]['postcode']


def get_postcode_completions(postcode_start: str) -> list[str]:
    '''Auto completes Postcode. Checks and updates cache'''
    if not isinstance(postcode_start, str):
        raise TypeError("Function expects a string.")

    cache = load_cache()
    if postcode_start in cache and 'completions' in cache[postcode_start]:
        return cache[postcode_start]['completions']

    response = req.get(f"{BASE_URL}/{postcode_start}/autocomplete", timeout=10)
    completions = get_result(response)

    entry = cache.get(postcode_start, {})
    entry['completions'] = completions
    cache[postcode_start] = entry
    save_cache(cache)

    return completions


def get_postcodes_details(postcodes: list[str]) -> dict:
    '''Returns postcode details'''
    if not isinstance(postcodes, list):
        raise TypeError("Function expects a list of strings.")
    for postcode in postcodes:
        if not isinstance(postcode, str):
            raise TypeError("Function expects a list of strings.")

    response = req.post(BASE_URL, json={"postcodes": postcodes}, timeout=10)
    return get_result(response)
