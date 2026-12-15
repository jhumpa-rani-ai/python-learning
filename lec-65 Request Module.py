import requests

response = requests.get("https://api.github.com")

print(response.status_code)
print(response.text)

# 200	OK – Request successful
# 201	Created – New resource created
# 400	Bad Request
# 401	Unauthorized
# 403	Forbidden
# 404	Not Found
# 500	Internal Server Error


# import requests

response = requests.get("https://www.google.com")

print("Status Code:", response.status_code)

if response.status_code == 200:
    print("Website is working!")
else:
    print("Website is not working!")