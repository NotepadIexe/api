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
        T: str = "T"
        for x in range(len(vardnica['daily']['sunrise'])):
            print(f"{x+1}.iraksts:)")
            print(f"Sunrise: {vardnica['daily']['sunrise'][x].split(T)[1]}")
            print(f"Sunset: {vardnica['daily']['sunset'][x].split(T)[1]}")
            print(f"Weather_code: {vardnica['daily']['weather_code'][x]}")
        

elif answer1.status_code == 400:
    print("Kluda pieprasījumā")
else:
    print("Kluda ir")
#2.UZD
lat = float(input("Ievadi lat: "))
lon = float(input("Ievadi lon: "))

param = {
    "latitude": lat,
    "longitude": lon,
    "daily": "temperature_2m_max,wind_speed_10m_max,daylight_duration,sunrise,sunset,daylight_duration",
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

        sunrise = daily["sunrise"][0].split("T")[1]
        sunset = daily["sunset"][0].split("T")[1]
        wind_speed = daily["wind_speed_10m_max"][0]
        daylight = daily["daylight_duration"][-1]//3600
        print(f"Maksimālā temperatūra: {daily['temperature_2m_max'][0]} °F")
        print(f"Dienasgaismas ilgums:  {daylight}h")
        print(f"Saules lēkts:          {sunrise}")
        print(f"Saules rietēšana:      {sunset}")
        print(f"Veja atrums:           {wind_speed}{daily_units['wind_speed_10m_max']}")

elif answer2.status_code == 400:
    print("Kluda pieprasījumā")
else:
    print("Kluda ir")

#3.UZD
time_zones = "Europe/Berlin"
lat_ainaz = 57.8636
lon_ainaz = 24.3586
forc_days = 7
param = {

    "latitude": lat_ainaz,
    "longitude": lon_ainaz,
    "timezone": time_zones,
    "forecast_days": forc_days,
    "daily": "apparent_temperature_max,apparent_temperature_min,rain_sum,snowfall_sum,temperature_2m_max",
}

answer3 = requests.get(url, params=param)
if answer3.status_code == 200:
    if len(answer3.text) == 0:
        print("Tukss pieprasījums")
    else:
        vardnica = answer3.json()
        sar_mervien = []
        for x in vardnica['daily_units']:
            sar_mervien.append([x,vardnica['daily_units'][x]])
        sar_vert = []
        for x in vardnica['daily']:
            sar_vert.append([x,vardnica['daily'][x]])
        print(f"Apparent Temperature Max{sar_vert[1][-1]}{sar_mervien[1][-1]}")
        print(f"Apparent Temperature Min{sar_vert[2][-1]}{sar_mervien[2][-1]}")
        print(f"Rain {sar_vert[3][-1]}{sar_mervien[3][-1]}")
        print(f"Snowfall {sar_vert[4][-1]}{sar_mervien[4][-1]}")
        print(f"Temperature  {sar_vert[-1][-1]}{sar_mervien[-1][-1]}")
elif answer3.status_code == 400:
    print("Kluda pieprasījumā")
else:
    print("Kluda ir")