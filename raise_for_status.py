import requests

url = "https://jsonplaceholder.typicode.com/users/999"

try:
    response = requests.get(url, timeout=10)

    response.raise_for_status()

    data = response.json()

    print(data["name"])

except requests.exceptions.RequestException as e:
    print("API error:", e)

