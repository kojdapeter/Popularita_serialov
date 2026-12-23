from extract import stiahni_epizody
from transform import transformuj_epizody

df = transformuj_epizody(stiahni_epizody("Black_clover", 31396))
print(df.tail(12))
print(df.dtypes)