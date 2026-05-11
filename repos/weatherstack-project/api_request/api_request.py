import requests
from dotenv import load_dotenv
import os

load_dotenv()

WEATHERSTACK_API_KEY = os.getenv("WEATHERSTACK_API_KEY")
API_URL = f"http://api.weatherstack.com/current?access_key={WEATHERSTACK_API_KEY}&query=Manila&units=m"

def fetch_data():
    print("Fetching data from Weatherstack")
    try:
        response = requests.get(API_URL)
        response.raise_for_status()
        data = response.json()
        
        # Check if API returned an error
        if 'error' in data:
            raise Exception(f"API Error: {data['error']}")
        
        # Check if required fields exist
        if 'current' not in data or 'location' not in data:
            print(f"Unexpected API response: {data}")
            raise KeyError(f"Missing expected fields in API response. Got keys: {data.keys()}")
        
        print("Data fetched successfully")
        return data
    except requests.exceptions.RequestException as e:
        print(f"Request error: {e}")
        raise

if __name__ == "__main__":
    fetch_data()
    