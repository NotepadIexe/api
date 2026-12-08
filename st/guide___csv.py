import csv
with open('5071e6be-50de-48c5-96b3-4adb1d06b0fb (6).csv', newline='', encoding="utf-8") as csvfile:
    spamreader = csv.reader(csvfile)
    sar = []
    for row in spamreader:
        sar.append(row)
    #1.UZD
    a=0
    for x in sar:
        if x[2] == "Rozes" and x[8] == "Piešķirts":
            pass
            #print(x) Vroed strada?? site viss sakrit bet tapat kinda shadyyy
    #2.UZd
    for x in sar:
        if "Agroresursu un ekonomikas institūts" in x[-4] or "Agroresursu un ekonomikas institūts" in x[-2]:
            pass
            #print(x) # pec idejas pareizi?? man kaut ka faila dati dublejas, bet ar json reader ka es sapratu tur nedublejas te man 41 tur 82
    #3.UZD
    for x in sar:
        z = x[-5][0:4]
        if len(z) > 1 and z.isdigit():  
            z = int(x[-5][0:4])
            if z - 2020 > 10:
                pass
                #print(x) pec idejas straada???? man atkal nekas ar failu nesakrit
#4.Uzd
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
