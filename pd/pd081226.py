import requests
import csv
url = "https://data.gov.lv/dati/lv/dataset/latvijas-iedzivotaju-skaits-pasvaldibas/resource/6492d8fa-8efa-4aee-885a-4982145a1e62"
asnswer = requests.get(url)
if asnswer.status_code == 200:
    if len(asnswer.text) == 0:
        print("Tukss pieprasījums")
        quit()
    else:
        asnswer.encoding = "utf-8"
        dati = list(csv.reader(asnswer.text.splitlines(),delimiter=","))
elif asnswer.status_code == 400:
    print("Kluda pieprasijuma")
    quit()
else:
    print("Kluda ir")
    quit()

