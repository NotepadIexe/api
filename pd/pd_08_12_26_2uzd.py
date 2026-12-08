import requests
import csv
url = "https://data.gov.lv/dati/dataset/593b3a12-c60d-4c7e-904b-312f876d7bb0/resource/6492d8fa-8efa-4aee-885a-4982145a1e62/download/ispv_pasvaldibas_iedzivotaju_skaits_20260701.csv"
asnswer = requests.get(url)
asnswer.encoding = "utf-8"
if asnswer.status_code == 200:
    if len(asnswer.text) == 0:
        print("Tukss pieprasījums")
        quit()
    else:
        dati = list(csv.reader(asnswer.text.splitlines(),delimiter=","))
elif asnswer.status_code == 400:
    print("Kluda pieprasijuma")
    quit()
else:
    print("Kluda ir")
    quit()

#1.5uzd
sar = dati[3:11] + dati[22:57]
print("1.5 uzdevums:")
for x in sar:
    print(" | ".join(x))
#1.6uzd  
def uzd1_6(sar):  
    def fun1(sar):
        return int(sar[-1])
    sar.sort(key=fun1)
    for x in sar:
        print(" | ".join(x))
#1.7uzd
def uzd1_7(sar):
    sar2 = []
    for x in sar:
        if int(x[-1]) >= 50000:
            sar2.append(x)
    for x in sar2:
        print(" | ".join(x))
#1.8uzd
#Cik salasami?

print("1.6 uzdevums:")
uzd1_6(sar)
print()
print("1.7 uzdevums:")
uzd1_7(sar)