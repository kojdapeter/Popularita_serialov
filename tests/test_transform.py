import pandas as pd
from transform import transformuj

def den(timestamp,views):
    return {"article" : "Naruto", "timestamp" : timestamp, "views" : views}

def test_vyhodi_duplikat():
    data = {"items": [den("2026121000", 1700), den("2026121000", 1700)]}
    df = transformuj(data)
    assert len(df) == 1

def test_vyhodi_chybajucu_hodnotu():
    data = {"items": [den("2026121000", None), den("2026122000", 1700)]}
    df = transformuj(data)
    assert len(df) == 1

def test_prevedie_datum():
    data = {"items": [den("2026121000", 1700)]}
    df = transformuj(data)
    assert df["datum"].iloc[0] == pd.Timestamp("2026-12-10")
