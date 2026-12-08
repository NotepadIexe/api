import requests
import csv
url = "https://prgal26.azurewebsites.net/"
asnswer = requests.get(url)
if asnswer.status_code == 200:
    if len(asnswer.text) == 0:
        print("Tukss pieprasījums")
        quit()
    else:
        asnswer.encoding = "utf-8"
        vardnica = asnswer.json()
elif asnswer.status_code == 400:
    print("Kluda pieprasijuma")
    quit()
else:
    print("Kluda ir")
    quit()
#1.5uzd
sar = []
for x in vardnica:
    if x['medal_type'] == 'gold':
        sar.append(x)
for x in sar:
    print(x)
print()
print("Sportisti ar zelta medalam!!!!!!!!!!!! Ne alfabetiska secibaa")
for x in sar:
    print(f"Vards: {x['name']}, valsts: {x['country']}")
print() #So printu vajag lai izvade butu smuka
#1.6uzd
def fun1(sar):
    return sar['name']
sar.sort(key=fun1)
print("Sportisti ar zelta medalam!!!!!!!!!!!! Alfabetiska secibaa")
for x in sar:
    print(f"Vards: {x['name']}, valsts: {x['country']}")