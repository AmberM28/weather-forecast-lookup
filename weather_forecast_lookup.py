"""
Weather Forecast Lookup
Retrieve the next available forecast interval for a U.S. ZIP code or city and state.
"""

import os
import requests

def get_user_input():

    while True: #user input for zip or city/ST
        choice = input("Would you like to search by Zip or City? ").strip().lower() # strip spaces and lowercase
        if choice == 'zip': #user pics zip
            zip_code = input("Enter a 5-digit U.S. ZIP code: ").strip()
            if zip_code.isdigit() and len(zip_code) == 5: #check zip is numeric and 5 digits
                return {'zip': zip_code}
            else:
                print("Invalid ZIP code. Please enter a 5-digit numeric ZIP.") #zip error message
        elif choice == 'city': #user pic city
            city = input("Enter city name: ").strip()
            state = input("Enter 2-letter state abbreviation (NE): ").strip().upper()
            if city and len(state) == 2 and state.isalpha():
                return {'city': city, 'state': state}
            else:
                print("Invalid city or state input.")
        else:
            print("Invalid choice. Please type 'zip' or 'city'.")


def get_temperature_unit():
    while True: #user select temp unit
        print("\nChoose temperature unit:")
        print("1. Fahrenheit (default)")
        print("2. Celsius")
        unit_choice = input("Enter 1 or 2: ").strip()
        if unit_choice == '1' or unit_choice == '':
            return 'imperial'
        elif unit_choice == '2':
            return 'metric'
        else:
            print("Invalid selection. Please enter 1 or 2: ")

def validate_city_state(city, state, api_key):
    geo_url = "https://api.openweathermap.org/geo/1.0/direct"
    params = {
        'q': f"{city},{state},US",
        'limit': 1,
        'appid': api_key
    }

    try:
        response = requests.get(geo_url, params=params, timeout=15)
        response.raise_for_status()
        results = response.json()
        if not results:
            return None  # Invalid city/state combo
        return results[0]  # Return geo result
    except Exception as e:
        print("Unable to validate location. Check your connection or API key.")
        return None

def get_weather(location_data, units, api_key):
    url = "https://api.openweathermap.org/data/2.5/forecast"
    params = {
        'units': units,
        'appid': api_key
    }

    if 'zip' in location_data:
        params['zip'] = f"{location_data['zip']},US"
    else:
        # Validate city and state first
        geo_info = validate_city_state(location_data['city'], location_data['state'], api_key)
        if not geo_info:
            print("Invalid city and state combination. Please try again.")
            return None

        # Use lat/lon for more accurate query
        params['lat'] = geo_info['lat']
        params['lon'] = geo_info['lon']

    try:
        response = requests.get(url, params=params, timeout=15)
        response.raise_for_status()
        data = response.json()

        if str(data.get('cod')) != "200":
            print(f"API error: {data.get('message', 'Unknown error')}")
            return None

        forecast = data['list'][0]
        return {
            'forecast_time': forecast.get('dt_txt', 'Unavailable'),
            'location': f"{data['city']['name']}, {data['city']['country']}",
            'temp': forecast['main']['temp'],
            'temp_max': forecast['main']['temp_max'],
            'temp_min': forecast['main']['temp_min'],
            'pressure': forecast['main']['pressure'],
            'humidity': forecast['main']['humidity'],
            'clouds': forecast['clouds']['all']
        }
    except requests.exceptions.HTTPError as http_err:
        print("Weather API returned an HTTP error. Check your API key or location.")
        return None
    except Exception as err:
        print("Unable to retrieve weather data.")
        return None


def display_weather(weather_data, units):

    unit_symbol = {
        'imperial': '°F',
        'metric': '°C',
    }[units]

    print("\n------ Weather Report ------")
    print(f"Forecast time (UTC): {weather_data['forecast_time']}")
    print(f"Location: {weather_data['location']}")
    print(f"Forecast Temperature: {weather_data['temp']}{unit_symbol}")
    print(f"Interval Maximum: {weather_data['temp_max']}{unit_symbol}")
    print(f"Interval Minimum: {weather_data['temp_min']}{unit_symbol}")
    print(f"Pressure: {weather_data['pressure']} hPa")
    print(f"Humidity: {weather_data['humidity']}%")
    print(f"Cloud Coverage: {weather_data['clouds']}%")
    print("----------------------------\n")


def main():
    api_key = os.getenv("OPENWEATHER_API_KEY")
    if not api_key:
        print("Set the OPENWEATHER_API_KEY environment variable before running.")
        return
    print("Welcome to the U.S. Temperature Lookup Program!")

    while True:
        location_data = get_user_input()
        units = get_temperature_unit()
        weather_data = get_weather(location_data, units, api_key)

        if weather_data:
            display_weather(weather_data, units)
        else:
            print("Could not retrieve climate forecast. Please try again.")

        again = input("Would you like to check another location? (y/n): ").strip().lower()
        if again != 'y':
            print("Thank you for using the Temperature Lookup Program!")
            break

if __name__ == "__main__":
    main()
