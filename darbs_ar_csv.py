import requests
url = "https://ej.uz/digiagenti"
answer1 = requests.get(url)
if answer1.status_code == 200:
    if len(answer1.text) == 0:
        print("Tukss pieprasījums")
    else:
        answer1.encoding = "ISO-8859-13"
        dati = answer1.text #file.read()
elif answer1.status_code == 400:
    print("Kluda pieprasījumā")
else:
    print("Kluda ir")

rindas = dati.split("\n")
for i in range(len(rindas)):
    rindas[i] = rindas[i].split(";")

for rinda in rindas[1:]:
    if rinda[0] == "Skola":
        pass

def fun1(rinda):
    return rinda[0] == "Skola"

def fun2(rinda):
    return rinda[1]

def fun3(rinda):
    """return len(rinda[-1].split(", ")) > 1 and rinda[-1].split(", ")[1] == "Rīga""" #toze der
    if len(rinda) <= 2:
        return False
    return "Rīga" == rinda[2].split(",")[1].strip()
jaunie_dati = list(filter(fun1, rindas))
jaunie_dati.sort(key=fun2)
jaunie_dati = list(filter(fun3, jaunie_dati))
for x in jaunie_dati:
    print(x)