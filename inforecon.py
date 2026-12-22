import sys 
import requests
import socket

if len(sys.argv) < 2:
    print("Usage: python3 " + sys.argv[0] + " <name of the site, such as example.com>")
    sys.exit(1)

site = sys.argv[1].split("://")[-1].split("/")[0]

try:
    req = requests.get("https://"+site, timeout=10)
except requests.exceptions.SSLError:
    sys.exit(site + " answers, but its certificate is not valid.")
except requests.Timeout:
    sys.exit(site + " did not answer within 10 seconds.")
except requests.RequestException:
    sys.exit("No answer from https://" + site + ". Check the name, and whether the site is up.")
print("\n"+str(req.headers))

try:
    gethostby_ = socket.gethostbyname(site)
except OSError:
    sys.exit("\nThe address of " + site + " was not found.")
print("\nThe IP address of "+site+" is: "+gethostby_ + "\n")

#ipinfo.io 

try:
    resp_ = requests.get("https://ipinfo.io/"+gethostby_+"/json", timeout=10).json()
except (requests.RequestException, ValueError):
    sys.exit("ipinfo.io did not answer, so the place of the address is not known.")

print("Location: "+resp_.get("loc", "not given"))
print("Region: "+resp_.get("region", "not given"))
print("City: "+resp_.get("city", "not given"))
print("Country: "+resp_.get("country", "not given"))
