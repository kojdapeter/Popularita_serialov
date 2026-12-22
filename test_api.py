import requests
import os
import json

os.makedirs("data/raw", exist_ok=True)

SERIALY = ["Naruto", "Jujutsu_Kaisen", "Demon_Slayer84949"]
HEADERS = {"User-Agent": "popularita-serialov/0.1 (https://github.com/kojdapeter)"} 

for serial in SERIALY:
    url = ("https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/"
        f"en.wikipedia/all-access/user/{serial}/daily/20261201/20261220")


    response = requests.get(url, headers=HEADERS, timeout=10)

    if response.status_code != 200:
        print(serial, "chyba:", response.status_code)
        continue
    
    spolu = 0

    data = response.json()

    with open (f"data/raw/{serial}.json", "w", encoding="utf-8") as subor:
        json.dump(data, subor, indent = 2)

    for item in data["items"]:
        spolu = spolu + item["views"]
    print(f"{serial}: {spolu} návštev")