import json 
import pandas as pd

def transformuj(data):

    df = pd.DataFrame(data["items"])
    df = df[["article","timestamp","views"]]

    pred = len(df)

    df = df.rename(columns={"article": "clanok", "timestamp" : "datum" , "views" : "pocet_navstev"})
    df["datum"] = pd.to_datetime(df["datum"], format="%Y%m%d%H")
    df = df.drop_duplicates(subset=["clanok", "datum"])
    df = df.dropna(subset=["pocet_navstev"])
    df["pocet_navstev"] = df["pocet_navstev"].astype(int)

    po = len(df)

    if pred!= po:
        print(f"Vyhodených riadkov:  {pred-po}")
    return df

def transformuj_epizody(data):

    df = pd.DataFrame(data)
    df = df[["season", "number", "name", "airdate"]]

    df = df.rename(columns={"season": "cislo_sezony", "number" : "cislo_epizody", "name" : "nazov", "airdate" : "datum_vydania"})
    df = df.dropna(subset=["cislo_epizody"])
    df = df.drop_duplicates(subset=["cislo_sezony", "cislo_epizody"])

    df["datum_vydania"] = pd.to_datetime(df["datum_vydania"], errors="coerce")

    return df

if __name__ == "__main__":
    with open("data/raw/Naruto.json", encoding="utf-8") as subor:
        data = json.load(subor)
        df = transformuj(data)
        print(df)
        print(df.dtypes)
        print("Spolu: ", df["pocet_navstev"].sum())