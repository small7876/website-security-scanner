import requests

url = input("Enter website URL: ").strip()
if not url.startswith(("http://", "https://")):
    url = "https://" + url
print("HTTPS:", "OK" if url.startswith("https://") else "Not Ok")
try:
    response = requests.get(url, timeout=5)
    print("Status Code:", response.status_code)
    headers = response.headers
    print("Server:", headers.get("Server", "Not Found"))
    print("Cookies:", len(response.cookies))
    print("Final URL:", response.url)
except requests.RequestException as e:
    print("Error fetching the website:", e)
    exit()

checks = [
    "Strict-Transport-Security",
    "Content-Security-Policy",
    "X-Frame-Options",
    "X-Content-Type-Options",
    "Referrer-Policy",
    "Permissions-Policy",
]

score = 0
for c in checks:
    if c in headers:
        score += 1
        print(c, ": OK")
    else:
        print(c, ": Not Ok")

print(f"Score: {score}/{len(checks)}")

with open("report.txt", "w") as f:
    f.write(f"URL: {url}\n")
    f.write(f"HTTPS: {'OK' if url.startswith('https://') else 'Not Ok'}\n")
    f.write(f"Status Code: {response.status_code}\n")
    f.write(f"Cookies: {len(response.cookies)}\n")
    f.write(f"Final URL: {response.url}\n")
    f.write(f"Server: {headers.get('Server', 'Not Found')}\n")
    for c in checks:
        f.write(f"{c}: {'OK' if c in headers else 'Not Ok'}\n")
    f.write(f"Score: {score}/{len(checks)}\n")

print("Report saved to report.txt")
