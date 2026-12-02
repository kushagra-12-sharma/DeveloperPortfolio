import json
import urllib.request

url = "https://api.github.com/users/kushagra-12-sharma"
with urllib.request.urlopen(url) as response:
    data = json.load(response)

with open("response.json", "w") as f:
    json.dump(data, f, indent=2)

print("Username:", data["login"])
print("Public repos:", data["public_repos"])
print("Saved to response.json")
