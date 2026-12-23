from extract import stiahni
from load import uloz
from transform import transformuj

SERIALY = ["Naruto","Jujutsu_Kaisen","Naruto54949"]

for serial in SERIALY:

    data = stiahni(serial)

    if data is None:
        continue

    df = transformuj(data)
    uloz(df,serial)

    print(f"{serial}: uložených {len(df)} dní")