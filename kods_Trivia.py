import requests
url = "https://opentdb.com/api_config.php" 
#1.UZD 

param = {
    
}

answer1 = requests.get(url, params=param)

if answer1.status_code == 200:
    if len(answer1.text) == 0:
        print("Tukss pieprasījums")
    else:
        vardnica = answer1.json()

elif answer1.status_code == 400:
    print("Kluda pieprasījumā")
else:
    print("Kluda ir")