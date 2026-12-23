SET search_path TO popularita_serialov;

SELECT n.datum, n.pocet_navstev, e.cislo_epizody
FROM navstevnost n
JOIN serial s ON s.serial_id = n.serial_id
LEFT JOIN epizoda e 
ON n.serial_id = e.serial_id AND n.datum = e.datum_vydania
WHERE s.clanok = 'Black_Clover'
ORDER BY n.datum;

SELECT s.nazov, EXTRACT (ISODOW FROM n.datum) AS den,
ROUND(AVG(n.pocet_navstev)) AS priemerna_navstevnost
FROM navstevnost n
JOIN serial s ON s.serial_id = n.serial_id
WHERE n.datum >= '2026-10-03'
GROUP BY s.nazov, den
ORDER BY s.nazov, den;