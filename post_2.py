import requests
url = "https://jsonplaceholder.typicode.com/posts"
products={
    "name":"laptop",
    "price":50000,
    "category":"electronics"

}
response=requests.post(url,json=products)
print(response)
print(response.json())