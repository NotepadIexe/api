import requests
url = "https://ej.uz/digiagenti"
def reque(url):
    answer1 = requests.get(url)
    if answer1.status_code == 200:
        if len(answer1.text) == 0:
            print("Tukss pieprasījums")
        else:
            answer1.encoding = "utf-8"
            dati = answer1.text #file.read()
            return dati

    elif answer1.status_code == 400:
        print("Kluda pieprasījumā")
    else:
        print("Kluda ir")

reque(url)
