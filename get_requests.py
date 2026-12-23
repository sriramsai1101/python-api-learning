import requests
url="https://jsonplaceholder.typicode.com/user/1"
response=requests.get(url)
print(response.status_code)
data=response.json()
print(data)