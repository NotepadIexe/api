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
        dati = list(csv.reader(asnswer.text.splitlines(),delimiter=","))
elif asnswer.status_code == 400:
    print("Kluda pieprasijuma")
    quit()
else:
    print("Kluda ir")
    quit()

#1.5uzd
sar = dati[4:11] + dati[22:57]
#1.6uzd  
def uzd1_6(sar):  
    def fun1(sar):
        return int(sar[-1])
    sar.sort(key=fun1)
    (sar)
#1.7uzd
def uzd1_7(sar):
    sar2 = []
    for x in sar:
        if int(x[-1]) >= 50000:
            sar2.append(x)
    print(sar2)
