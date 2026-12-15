# Weather Forecast Lookup

## Overview
An interactive Python command line application that retrieves the next available weather forecast interval for U.S. locations through OpenWeather. This project demonstrates API integration, location validation, JSON processing and clear communication of results.

## Features
- Search by five-digit U.S. ZIP code or city and two-letter state abbreviation.
- Choose Fahrenheit or Celsius.
- Display forecast timestamp, temperature, interval minimum and maximum, pressure, humidity and cloud coverage.
- Look up another location without restarting the application.
- Handle invalid inputs and failed API requests.

## Getting started
Use Python 3.8 or later, internet access, and an OpenWeather API key with access to the forecast and geocoding endpoints.

```bash
python -m pip install -r requirements.txt
```

In Windows PowerShell, set the key for the current session:

```powershell
$env:OPENWEATHER_API_KEY = "YOUR_NEW_API_KEY"
python weather_forecast_lookup.py
```

On macOS/Linux, use `export OPENWEATHER_API_KEY="YOUR_NEW_API_KEY"` instead. Never commit an actual key to GitHub.

Example: choose Zip, enter 68102, then select Fahrenheit. The program prints the next available forecast interval, not a live observation or daily high/low.

## Data source
[OpenWeather](https://openweathermap.org/) forecast and geocoding APIs. Responses and availability depend on the external service and the user's API subscription.

## Limitations
The application is intended for U.S. locations. It displays only the first forecast interval; actual weather can differ from predictions. Internet access and valid credentials are required. Live API responses must be verified with a new key.

## Skills demonstrated
REST API integration, JSON parsing, input validation, geographic lookup, environmental configuration, error handling and formatted output.
