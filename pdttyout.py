import requests
import csv
url = "https://data.gov.lv/dati/dataset/e72f8947-ee6e-47b6-8eb5-49b7d667734e/resource/84035a3c-4858-436f-a3b9-92013f1ce587/download/ciemu-un-mazciemu-skaits-no-2021-gada-1-julija.csv"
asnswer = requests.get(url)
if asnswer.status_code == 200:
    if len(asnswer.text) == 0:
        print("Tukss pieprasījums")
        quit()
    else:
        asnswer.encoding = "utf-8"
        dati = list(csv.reader(asnswer.text.splitlines(),delimiter=";"))
elif asnswer.status_code == 400:
    print("Kluda pieprasījumā")
    quit()
else:
    print("Kluda ir")
    quit()
###############################
def uzd_1_5(dati):
    sar = []
    for x in dati:
        if "2026" in x[0]:
            sar.append(x)
    for x in sar:
        print(x)
###############################
def uzd_1_6(dati):
    def fun1(dati):
        return dati[1]
    dati.sort(key=fun1)
    for x in dati:
        print(x)
###############################
def uzd_1_7(dati):
    sar = []
    for x in dati[1:]:
        if int(x[2]) < int(x[3]):
            sar.append(x)
    for x in sar:
        print(x)
###############################
url = "https://openlibrary.org/search.json?author=Rainis"
answer2 = requests.get(url)

if answer2.status_code == 200:
    if len(answer2.text) == 0:
        print("Tukss pieprasījums")
        quit()
    else:
        vardnica = answer2.json()
elif answer2.status_code == 400:
    print("Kluda pieprasījumā")
    quit()
else:
    print("Kluda ir")
    quit()
#################################
def uzd_2_5(vardnica):
    for x in vardnica["docs"]:
        print(x["title"])
uzd_2_5(vardnica)