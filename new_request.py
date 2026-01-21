import requests

response = requests.get("https://api.github.com")
print(response.status_code)

coordinates = 10, 20
print(type(coordinates))

##requests, json, os,
##datetime