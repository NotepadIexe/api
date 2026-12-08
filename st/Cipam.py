import requests
import csv

# 1.2. URL, kur atlasīti visi userId == 2 ieraksti:
# https://jsonplaceholder.typicode.com/posts?userId=2

url = "https://data.gov.lv/dati/dataset/e72f8947-ee6e-47b6-8eb5-49b7d667734e/resource/84035a3c-4858-436f-a3b9-92013f1ce587/download/ciemu-un-mazciemu-skaits-no-2021-gada-1-julija.csv"
asnswer = requests.get(url)

if asnswer.status_code == 200:
    if len(asnswer.text) == 0:
        print("Tukss pieprasījums")
        quit()
    else:
        asnswer.encoding = "utf-8"
        dati = list(csv.reader(asnswer.text.splitlines(), delimiter=";"))
        if len(dati) == 0:
            print("Tukšs masīvs")
            quit()
elif asnswer.status_code == 400:
    print("Kluda pieprasījumā")
    quit()
else:
    print("Kluda ir")
    quit()

###############################
def uzd_1_5(dati):
    sar = []
    for x in dati[1:]:
        if "2026" in x[0]:
            sar.append(x)
    for x in sar:
        print(x)
    return sar

###############################
def uzd_1_6(sar):
    def fun1(x):
        return x[1]
    sar.sort(key=fun1)
    for x in sar:
        print(x)
    return sar

###############################
def uzd_1_7(sar):
    rez = []
    for x in sar:
        if x[2].isdigit() and x[3].isdigit():
            if int(x[2]) < int(x[3]):
                rez.append(x)
    for x in rez:
        print(x)

atlasitie = uzd_1_5(dati)
sakartotie = uzd_1_6(atlasitie)
uzd_1_7(sakartotie)

###############################
url = "https://openlibrary.org/search.json?author=Rainis"
answer2 = requests.get(url)

if answer2.status_code == 200:
    if len(answer2.text) == 0:
        print("Tukss pieprasījums")
        quit()
    else:
        answer2.encoding = "utf-8"
        vardnica = answer2.json()
        if len(vardnica.get("docs", [])) == 0:
            print("Tukšs masīvs")
            quit()
elif answer2.status_code == 400:
    print("Kluda pieprasījumā")
    quit()
else:
    print("Kluda ir")
    quit()

#################################
def uzd_2_5(vardnica):
    for x in vardnica["docs"]:
        nosaukums = x.get("title", "-")
        autors = ", ".join(x.get("author_name", ["-"]))
        gads = str(x.get("first_publish_year", "-"))
        print(f"{nosaukums[:40].ljust(42)} | {autors[:25].ljust(27)} | {gads.ljust(6)}")

uzd_2_5(vardnica)

#################################
url_azimovs = "https://openlibrary.org/search.json?q=I+Robot+Isaac+Asimov"
answer3 = requests.get(url_azimovs)

if answer3.status_code == 200:
    if len(answer3.text) == 0:
        print("Tukss pieprasījums")
        quit()
    else:
        answer3.encoding = "utf-8"
        vardnica3 = answer3.json()
        if len(vardnica3.get("docs", [])) == 0:
            print("Tukšs masīvs")
            quit()
elif answer3.status_code == 400:
    print("Kluda pieprasījumā")
    quit()
else:
    print("Kluda ir")
    quit()

def uzd_2_6(vardnica):
    for x in vardnica["docs"]:
        nosaukums = x.get("title", "-")
        autors = ", ".join(x.get("author_name", ["-"]))
        gads = str(x.get("first_publish_year", "-"))
        if "robot" in nosaukums.lower() and "asimov" in autors.lower():
            print(f"{nosaukums[:40].ljust(42)} | {autors[:25].ljust(27)} | {gads.ljust(6)}")

uzd_2_6(vardnica3)

#################################
url_orvels = "https://openlibrary.org/search.json?author=George+Orwell"
answer4 = requests.get(url_orvels)

if answer4.status_code == 200:
    if len(answer4.text) == 0:
        print("Tukss pieprasījums")
        quit()
    else:
        answer4.encoding = "utf-8"
        vardnica4 = answer4.json()
        if len(vardnica4.get("docs", [])) == 0:
            print("Tukšs masīvs")
            quit()
elif answer4.status_code == 400:
    print("Kluda pieprasījumā")
    quit()
else:
    print("Kluda ir")
    quit()

def uzd_2_7(vardnica):
    gramatas = []
    for x in vardnica["docs"]:
        gads = x.get("first_publish_year")
        if isinstance(gads, int) and gads >= 1945:
            nosaukums = x.get("title", "-")
            autors = ", ".join(x.get("author_name", ["George Orwell"]))
            gramatas.append([gads, nosaukums, autors])

    def kartot_pec_gada(elem):
        return elem[0]

    gramatas.sort(key=kartot_pec_gada)

    for g in gramatas:
        print(f"{str(g[0]).ljust(6)} | {g[1][:40].ljust(42)} | {g[2][:25].ljust(27)}")

uzd_2_7(vardnica4)
