import requests
import os
import json


HEADERS = {"User-Agent": "popularita-serialov/0.1 (https://github.com/kojdapeter)"} 

def stiahni(serial,od,do):

    od_text = od.strftime("%Y%m%d")
    do_text = do.strftime("%Y%m%d")

    url = ("https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/"
        f"en.wikipedia/all-access/user/{serial}/daily/{od_text}/{do_text}")

    print(url)

    response = requests.get(url, headers=HEADERS, timeout=10)

    if response.status_code != 200:
        print(serial, "chyba:", response.status_code)
        return None
    
    data = response.json()

    priecinok = f"data/raw/{serial}"
    os.makedirs(priecinok, exist_ok=True)
    with open (f"{priecinok}/navstevnost_{od_text}_{do_text}.json", "w", encoding="utf-8") as subor:
        json.dump(data, subor, indent = 2)

    return data

def stiahni_epizody(serial, tvmaze_id):

    url = (f"https://api.tvmaze.com/shows/{tvmaze_id}/episodes")

    response = requests.get(url, headers=HEADERS, timeout=10)

    if response.status_code != 200:
        print(serial, "chyba: ", response.status_code)
        return None

    data = response.json()

    priecinok = f"data/raw/{serial}"
    os.makedirs(priecinok , exist_ok=True)
    with open (f"{priecinok}/epizody.json", "w", encoding="utf-8") as subor:
        json.dump(data, subor, indent = 2)

    return data