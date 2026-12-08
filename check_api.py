import urllib.request
url = "https://api.github.com"
with urllib.request.urlopen(url) as response:
    print("Status:", response.status)
    print(response.read()[:200])