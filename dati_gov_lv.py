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
        if len(rindas[i]) > 1 and rindas[i][0] != "SWEDEN)\"" and rindas[i][0] != "SE - 268 81  Svalöv":
            sar.append(rindas[i])
#1.UZd
    for x in sar[1:]:
            if x[2] == "Rozes" and x[8] == "Piešķirts":
                pass
                #print(x)    
#2.Uzd
    for x in sar[1:]:
        if x[13] != x[-1]:
            if x[13] == "\"\"Agroresursu un ekonomikas institūts\"\"":
                print(x[0])
