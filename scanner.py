import requests
url = input("website URL: ")
if not url.startswith("http"):
    url = "https://" + url
r = requests.get(url)
print("status", r.status_code)
print(r.headers)
checks =["Strict-Transport-Security", "X-Frame-Options", "X-XSS-Protection", "X-Content-Type-Options", "Content-Security-Policy"]
for c in checks:
    print(c, "Ok" if c in r.headers else "Not Ok")
print("HTTPS" if url.startswith("https://") else "NOT OK")
score = sum(1 for c in checks if c in r.headers)
print("score", score, "/5", len(checks))
with open("report.txt", "w") as f:
    f.write(url)
    f.write("\nstatus: " + str(r.status_code))
    for c in checks:
        f.write("\n" + c + ": " + ("Ok" if c in r.headers else "Not Ok"))
    f.write("\nscore: " + str(score) + "/" + str(len(checks)))
