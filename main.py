from extract import stiahni
from load import uloz
from transform import transformuj_epizody
from transform import transformuj
from datetime import date, timedelta, datetime
from extract import stiahni_epizody 
from load import uloz_epizody


print(f"--- Beh  {datetime.now():%Y-%m-%d %H:%M} --- ")
SERIALY = {
    "Naruto" : 495,
    "Jujutsu_Kaisen" : 48450,
    "Black_Clover" : 31396
}

POCET_DNI = 90

do = date.today() - timedelta(days=1)
od = date.today() - timedelta(days=POCET_DNI)

print(od,do)

for serial, tvmaze_id in SERIALY.items():

    data = stiahni(serial,od,do)

    if data is None:
        continue

    df = transformuj(data)
    uloz(df,serial)

    epizody = stiahni_epizody(serial,tvmaze_id)
    
    if epizody is not None:
        uloz_epizody(transformuj_epizody(epizody),serial)

    print(f"{serial}: uložených {len(df)} dní")