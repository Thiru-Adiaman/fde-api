import requests
import json

url = input("Enter the URL to check: ")

response = requests.get(url)

print("Status:", response.status_code)

data = response.json()


if response.status_code == 200:
    login = data.get("login")
    public_repos = str(data.get("public_repos"))
    print("current user login", login)
    print("public repos", public_repos)
    expected_login = input("Enter the expected login: ")
    assert login == expected_login, f"Expected login '{expected_login}', but got '{login}'"

else:
    print("Error: Check if the URL is correct and the server is reachable.")


