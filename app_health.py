import urllib.request

url = "https://www.google.com"

try:
    response = urllib.request.urlopen(url, timeout=5)

    print("Application Health Checker")
    print("--------------------------")
    print("Website:", url)
    print("Status Code:", response.status)
    print("Application is UP")

except Exception:
    print("Application Health Checker")
    print("--------------------------")
    print("Website:", url)
    print("Application is DOWN")
