import requests
url="https://jsonplaceholder.typicode.com/users"
user={
    "name":"sriram",
    "email":"sriram@gmail.com",
    "city":"hyderabad"

}
response=requests.post(url,json=user)
print(response.status_code)
print(response.json())