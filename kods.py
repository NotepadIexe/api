import requests

url = "https://api.open-meteo.com/v1/forecast?latitude=56.5064&longitude=27.3306&daily=sunrise,sunset,weather_code"
answer = requests.get(url)
    
if answer.status_code == 200:
    if len(answer.text) == 0:
        print("Tukss pieprasījums")
    else:
        lat = int(input("Ieavdi lat: "))
        lon = int(input("Ieavdi lon: "))
        param = {
    "latitude": lat,
    "longitude": lon,
    "daily": "temperature_2m,wind_speed_10m,daylight_duration,sunrise,sunset",
    "daily": "temperature_2mdaylight_duration,sunrise,sunset",
    "temperature_unit": "fahrenheit",
    "wind_speed_unit": "ms",


        }
        answer1 = requests.get(url, params = param)    
        vardnica = answer1.json()
        print(vardnica)
elif answer.status_code == 400:
    print("Kluda pieprasījumā")
else:
    print("Kluda ir")