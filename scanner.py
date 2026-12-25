import requests

url = input("Enter website URL: ")
print("HTTPS:", "OK" if url.startswith("https://") else "Not Ok")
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

with open("report.txt", "w") as f:
    f.write(f"URL: {url}\n")
    f.write(f"HTTPS: {'OK' if url.startswith('https://') else 'Not Ok'}\n")
    f.write(f"Status Code: {response.status_code}\n")
    for c in checks:
        f.write(f"{c}: {'OK' if c in headers else 'Not Ok'}\n")

print("Report saved to report.txt")
