import requests
url="https://jsonplaceholder.typicode.com/users"
try:
    response=requests.get(url,timeout=10)
    users=response.json()
    for user in users:
        print("ID:",user["id"])
        print("NAME:",user["name"])
        print("EMAIL:",user["email"])
        print("ADDRESS",user["address"]["city"])
        print("COMPANY AND NAME: ",user["company"]["name"])
        print("----------------------")
except requests.exceptions.RequestException as e:
    print("API ERROR",e)