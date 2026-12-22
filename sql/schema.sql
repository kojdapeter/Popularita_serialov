CREATE SCHEMA IF NOT EXISTS popularita_serialov;
SET search_path TO popularita_serialov;

CREATE TABLE IF NOT EXISTS serial(
    serial_id SERIAL PRIMARY KEY,
    nazov VARCHAR(255) NOT NULL,
    clanok VARCHAR(255) NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS epizoda(
    epizoda_id SERIAL PRIMARY KEY,
    serial_id INT NOT NULL REFERENCES serial(serial_id),
    cislo_sezony INT NOT NULL,
    cislo_epizody INT NOT NULL,
    nazov VARCHAR(255) NOT NULL,
    datum_vydania DATE, 
    UNIQUE (serial_id, cislo_sezony, cislo_epizody)
);

CREATE TABLE IF NOT EXISTS navstevnost(
    serial_id INT NOT NULL REFERENCES serial(serial_id),
    datum DATE NOT NULL,
    pocet_navstev INT NOT NULL CHECK (navstevnost.pocet_navstev >= 0),
    PRIMARY KEY (serial_id, datum)
);