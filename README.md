# Popularita anime seriálov

Cez víkend rastie návštevnosť všetkých troch seriálov. Black Clover, ktorému
v sobotu vychádza nová epizóda, však stúpne o 59 %, kým seriály bez nových
epizód len o 7 až 13 %. Záujem vrcholí v nedeľu a do piatka klesne o 44 %.

## Ako to funguje

- `extract.py` stiahne dáta z API a uloží ich v pôvodnom tvare ako JSON
- `transform.py` ich pomocou pandas vyčistí a pripraví do tabuľky
- `load.py` ich zapíše do PostgreSQL, opakované spustenie nevytvorí duplikáty
- `main.py` spustí všetky kroky pre každý seriál

## Spustenie

Potreba Python 3 a PostgreSQL.

```bash
git clone https://github.com/kojdapeter/popularita-serialov.git
cd popularita-serialov
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
createdb serialy
psql serialy -f sql/schema.sql
python main.py
psql serialy -f sql/analyza.sql
```

## Obmedzenia

- Meria sa záujem o článok na Wikipédii, nie počet divákov.
- Čísla sú priemery, premiéra série ich mohla zvýšiť.
- Vysielal sa len jeden zo seriálov, ide teda o súvislosť, nie o dôkaz.

## Zdroje

- Návštevnosť: Wikimedia Analytics API (CC0)
- Epizódy: [TVmaze](https://www.tvmaze.com) (CC BY-SA)

### Cez Docker

```bash
cp .env.example .env
docker compose up -d --build
docker compose logs pipeline
```