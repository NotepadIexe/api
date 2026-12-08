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
print(sar)