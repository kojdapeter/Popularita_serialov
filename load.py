import json
import psycopg
from transform import transformuj
import pandas as pd
import os 

DATABAZA = os.environ.get("DATABAZA", "dbname=serialy")

UPSERT = """
INSERT INTO popularita_serialov.navstevnost (serial_id,datum,pocet_navstev)
VALUES (%s, %s, %s)
ON CONFLICT (serial_id,datum) 
DO UPDATE SET pocet_navstev = EXCLUDED.pocet_navstev; 
"""

def uloz(df,clanok):
    with psycopg.connect(DATABAZA) as conn:
        conn.execute(
            """
            INSERT INTO popularita_serialov.serial (nazov,clanok)
            VALUES (%s,%s)
            ON CONFLICT (clanok) DO NOTHING
            """,
            (clanok.replace("_", " "), clanok),
        )        
        riadok = conn.execute("SELECT serial_id FROM popularita_serialov.serial WHERE clanok = %s",(clanok,),
        ).fetchone()

        if riadok is None:
            raise ValueError(f"Seriál {clanok} nie je v tabuľke serial")
        serial_id = riadok[0]

        for r in df.itertuples():
            conn.execute(UPSERT,(serial_id,r.datum,r.pocet_navstev))

UPSERT_EPIZODA = """
INSERT INTO popularita_serialov.epizoda (serial_id,cislo_sezony,cislo_epizody,nazov,datum_vydania)
VALUES (%s,%s,%s,%s,%s)
ON CONFLICT (serial_id, cislo_sezony, cislo_epizody)
DO UPDATE SET datum_vydania = EXCLUDED.datum_vydania, nazov = EXCLUDED.nazov
"""

def uloz_epizody(df,clanok):
    with psycopg.connect(DATABAZA) as conn:
        riadok = conn.execute("SELECT serial_id FROM popularita_serialov.serial WHERE CLANOK = %s",(clanok,),
        ).fetchone()

        if riadok is None:
            raise ValueError(f"Seriál {clanok} nie je v tabuľke seriál")
        serial_id = riadok[0]

        for r in df.itertuples():
            datum = None if pd.isna(r.datum_vydania) else r.datum_vydania
            conn.execute(
                UPSERT_EPIZODA,
                (serial_id,r.cislo_sezony,r.cislo_epizody,r.nazov,datum),
            )

if __name__ == "__main__":
    with open("data/raw/Naruto.json", encoding="utf-8") as subor:
        data = json.load(subor)

    uloz(transformuj(data),"Naruto")
    print("Hotovo")