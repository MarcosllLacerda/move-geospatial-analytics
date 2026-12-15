-- Execute only against data already projected to SIRGAS 2000 / UTM 23S.
-- The caller registers territories(id, wkb) and stations(id, wkb) as temporary relations.
LOAD spatial;

WITH t AS (SELECT id, ST_GeomFromWKB(wkb) AS geom FROM territories),
     s AS (SELECT id, ST_GeomFromWKB(wkb) AS geom FROM stations),
     covered AS (SELECT ST_Union_Agg(ST_Buffer(geom, 1000)) AS geom FROM s)
SELECT t.id,
       ST_Area(t.geom) / 1000000 AS area_km2,
       ST_Area(ST_Intersection(t.geom, covered.geom)) / 1000000 AS covered_km2
FROM t CROSS JOIN covered
WHERE ST_Intersects(t.geom, covered.geom)
ORDER BY t.id;
