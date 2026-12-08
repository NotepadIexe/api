import requests
import csv
url = "https://data.gov.lv/dati/dataset/cb6831cb-1d89-44a3-b889-b43c411df4fe/resource/7f68f6fc-a0f9-4c31-b43c-770e97a06fda/download/vakances-2024-02-23.csv"
asnswer = requests.get(url)
if asnswer.status_code == 200:
    if len(asnswer.text) == 0:
        print("Tukss pieprasījums")
        quit()
    else:
        asnswer.encoding = "utf-8"
        dati = list(csv.reader(asnswer.text.splitlines(),delimiter=","))
elif asnswer.status_code == 400:
    print("Kluda pieprasījumā")
    quit()
else:
    print("Kluda ir")
    quit()
sar=[]
#5
"""def fun1(dati):
    a = dati[1][:4]
    b = dati[1][5:7]
    c = dati[1][8:]
    return a,b,c

dati.sort(key=fun1)  
print(dati[-4])
print(dati[-3])
print(dati[-2])"""
#6
"""sar1 = []
for x in dati:
    y = x[-2].split(", ")
    if "Jūrmala" in y:
        sar1.append([x[3],x[4],x[5],x[6],x[10]])
print(sar1)"""
#7
"""sar2 = []
for x in dati:
    y = x[3]
    if "SKOLOTĀJS" in y:
        sar2.append([x[1],x[5],x[6],x[-4],x[-2]])
print(sar2)"""
#8
"""for x in dati:
    z:str = x[3]
    y:str = x[3].capitalize()
    x [3]= x[3].replace(z,y)
print(dati)"""
#9