import requests

url = "https://api.open-meteo.com/v1/forecast?latitude=56.5064&longitude=27.3306&daily=sunrise,sunset,weather_code"
answer = requests.get(url)
    
if answer.status_code == 200:
    if len(answer.text) == 0:
        print("Tukss pieprasījums")
    else:
        answer.encoding = "utf-8"
        vardnica = answer.json()
        print(vardnica)
elif answer.status_code == 400:
    print("Kluda pieprasījumā")
else:
    print("Kluda ir")
sar = []
for x in vardnica:
    sar.append(x)
print(sar)