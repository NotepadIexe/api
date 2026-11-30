import requests
url = "https://data.gov.lv/dati/lv/datastore/dump/5071e6be-50de-48c5-96b3-4adb1d06b0fb"
answer1 = requests.get(url)
if answer1.status_code == 200:
    if len(answer1.text) == 0:
        print("Tukss pieprasījums")
    else:
        answer1.encoding = "utf-8"
        dati = answer1.text
elif answer1.status_code == 400:
    print("Kluda pieprasījumā")
else:
    print("Kluda ir")
with open("x.txt", "r", encoding="utf-8") as file:
    text = file.read()
    sar = []
    rindas = text.split("\n")
    sar = []
    for i in range(len(rindas)):
        rindas[i] = rindas[i].split(",")
        if len(rindas[i]) > 1:
            sar.append(rindas[i])
    print(sar[1])