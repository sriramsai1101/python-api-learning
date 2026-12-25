import requests
url = "https://jsonplaceholder.typicode.com/posts/1"
updated_post={
    "title":"learning python APIs",
    "body":"Iam learning GET,POST and PUT requests ",
    "userID":1

}
response=requests.put(url,json=updated_post)
print(response.status_code)
print(response.json())