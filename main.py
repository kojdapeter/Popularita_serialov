from extract import stiahni
from load import uloz
from transform import transformuj
from datetime import date, timedelta


SERIALY = ["Naruto","Jujutsu_Kaisen","Naruto54949"]

POCET_DNI = 7
do = date.today() - timedelta(days=1)
od = date.today() - timedelta(days=POCET_DNI)

print(od,do)

for serial in SERIALY:
    
    data = stiahni(serial,od,do)

    if data is None:
        continue

    df = transformuj(data)
    uloz(df,serial)

    print(f"{serial}: uložených {len(df)} dní")