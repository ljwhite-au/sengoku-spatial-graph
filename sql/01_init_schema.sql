CREATE EXTENSION IF NOT EXISTS postgis;
CREATE EXTENSION IF NOT EXISTS pgrouting;

CREATE TABLE omi_castles_raw (
    wikidata_qid   TEXT PRIMARY KEY,
    name_en        TEXT,
    name_ja        TEXT,
    castle_type    TEXT,
    latitude       DOUBLE PRECISION,
    longitude      DOUBLE PRECISION,
    inception_date TEXT,
    dissolved_date TEXT,
    geom           GEOMETRY(Point, 4326)
);

CREATE INDEX idx_omi_castles_geom ON omi_castles_raw USING GIST (geom);
