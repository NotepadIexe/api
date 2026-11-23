import requests

url = "https://api.open-meteo.com/v1/forecast"
#1.UZD
lat_rez = 56.505
lon_rez = 27.334

param = {
    "latitude": lat_rez,
    "longitude": lon_rez,
    "daily": "sunrise,sunset,weather_code",
}

answer1 = requests.get(url, params=param)
if answer1.status_code == 200:
    if len(answer1.text) == 0:
        print("Tukss pieprasījums")
    else:
        vardnica = answer1.json()
        print(f"Sunrise: {vardnica['daily']['sunrise']}")
        print(f"Sunset: {vardnica['daily']['sunset']}")
        print(f"Weather_code: {vardnica['daily']['weather_code']}")
        

elif answer.status_code == 400:
    print("Kluda pieprasījumā")
else:
    print("Kluda ir")
#2.UZD
"""lat = float(input("Ievadi lat: "))
lon = float(input("Ievadi lon: "))

param = {
    "latitude": lat,
    "longitude": lon,
    "daily": "temperature_2m_max,wind_speed_10m_max,daylight_duration,sunrise,sunset",
    "temperature_unit": "fahrenheit",
    "wind_speed_unit": "ms",
    "timezone": "auto",
    "forecast_days": 1,
}
answer2 = requests.get(url, params=param)

if answer2.status_code == 200:
    if len(answer2.text) == 0:
        print("Tukss pieprasījums")
    else:

        vardnica = answer2.json()
        daily = vardnica["daily"]
        daily_units = vardnica["daily_units"]

        seconds = daily["daylight_duration"][0]
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)

        sunrise = daily["sunrise"][0].split("T")[1]
        sunset = daily["sunset"][0].split("T")[1]
        wind_speed = daily["wind_speed_10m_max"][0]
        indent = "    "
        print()
        print(vardnica)
        print()
        print(f"{indent}Maksimālā temperatūra: {daily['temperature_2m_max'][0]} °F")
        print(f"{indent}Dienasgaismas ilgums:  {hours} h {minutes} min")
        print(f"{indent}Saules lēkts:          {sunrise}")
        print(f"{indent}Saules rietēšana:      {sunset}")
        print(f"{indent}Veja atrums:           {wind_speed}{daily_units['wind_speed_10m_max']}")

elif answer.status_code == 400:
    print("Kluda pieprasījumā")
else:
    print("Kluda ir")"""