import requests
from time import sleep
url = "https://opentdb.com/api.php" 

#1.UZD
"""param = {
    "amount": 15,
    "category": 23,
    "difficulty": "easy",
}
answer1 = requests.get(url,params= param)

if answer1.status_code == 200:
    if len(answer1.text) == 0:
        print("Tukss pieprasījums")
    else:
        vardnica = answer1.json()
        jaut = []
        atb_p = []
        atb_np = []
        for x in vardnica["results"]:
            for y in x:
                if y == "question":
                    jaut.append(x[y])
                elif y == "correct_answer":
                    atb_p.append(x[y])
                elif y == "incorrect_answers":
                    atb_np.append(x[y])
        jauns_sar = []
        for x in range(len(jaut)):
            jauns_sar.append([jaut[x],atb_p[x],atb_np[x],])
        jauns_sar.sort()
        for x in range(len(jauns_sar)):
            print(f"Nr.p.k{x+1}")
            print(f"    Jautajums: {jauns_sar[x][0]}")
            print(f"    Pareiza atbilde: {jauns_sar[x][1]}")
            print(f"    Nepareiza atbilde: {jauns_sar[x][2]}") 
elif answer1.status_code == 400:
    print("Kluda pieprasījumā")
else:
    print("Kluda ir")"""
#2.UZD

"""param = {
    "amount": 50,
    "category": 9,
    "type": "multiple",
}
expected = int(input("Ievadi velamo ierakstu skaitu: "))
expected1 = expected 
sar = []
while expected > 0:
    sleep(5.1)
    answer = requests.get(url, params=param)
    if answer.status_code == 200:
        if len(answer.text) == 0:
            print("Tukss pieprasījums")
        else:
            v = answer.json()
            sar.append(v)
    elif answer.status_code == 400:
        print("Kluda pieprasījumā")
    else:
        print("Kluda ir")
    expected -= 50

expected = 0
jaut = []
atb_p = []
atb_np = []
for z in sar:
    a = 0
    for x in z["results"]:
        for y in x:
            if y == "question":
                jaut.append(x[y])
            elif y == "correct_answer":
                atb_p.append(x[y])
            elif y == "incorrect_answers":
                atb_np.append(x[y])
        jauns_sar = []
        for x in range(len(jaut)):
            jauns_sar.append([jaut[x],atb_p[x],atb_np[x],])
        for x in range(len(jauns_sar)):
            if expected1 == expected:
                break
            else:
                print(f"Nr.p.k{expected+a+1}")
                print(f"    Jautajums: {jaut[x]}, Pareiza atbilde: {atb_p[x]}, Nepareiza atbilde: {atb_np[x]}")
                expected += 1
    a += 50"
"""
        
#3.UZD
"""theam = int(input("Ievadi cipau no 9 lidz 32: "))
param = {
    "amount": 50,
    "category": theam,
}
expected = int(input("Ievadi velamo ierakstu skaitu: "))
if expected > 50:
    print("50 ir max")
    quit()

expected1 = expected 
sar = []
while expected > 0:
    answer = requests.get(url, params=param)
    if answer.status_code == 200:
        if len(answer.text) == 0:
            print("Tukss pieprasījums")
        else:
            v = answer.json()
            sar.append(v)
    elif answer.status_code == 400:
        print("Kluda pieprasījumā")
    else:
        print("Kluda ir")
    expected -= 50

expected = 0
jaut = []
atb_p = []
atb_np = []
for z in sar:
    a = 0
    for x in z["results"]:
        for y in x:
            if y == "question":
                jaut.append(x[y])
            elif y == "correct_answer":
                atb_p.append(x[y])
            elif y == "incorrect_answers":
                atb_np.append(x[y])
        jauns_sar = []
        for x in range(len(jaut)):
            jauns_sar.append([jaut[x],atb_p[x],atb_np[x],])
        for x in range(len(jauns_sar)):
            if expected1 == expected:
                break
            else:
                print(f"Nr.p.k{expected+a+1}")
                print(f"    Jautajums: {jaut[x]}, Pareiza atbilde: {atb_p[x]}, Nepareiza atbilde: {atb_np[x]}")
                expected += 1
    a += 50
"""