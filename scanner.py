import requests

url = input("Enter website URL: ")
response = requests.get(url)
print("Status Code:", response.status_code)
headers = response.headers

checks = [
    "Strict-Transport-Security",
    "Content-Security-Policy",
    "X-Frame-Options",
    "X-Content-Type-Options",
    "Referrer-Policy",
    "Permissions-Policy",
]

for c in checks:
    if c in headers:
        print(c, ": OK")
    else:
        print(c, ": Not Ok")
