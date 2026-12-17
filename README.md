# Sengoku Spatial Graph

An open, PostGIS-ready spatial network dataset modeling fortifications, transport corridors, and temporal clan control across Sengoku-period Japan (`1467–1615`).

## Current Scope: Phase 1 Pilot (Ōmi Province)
The initial MVP focuses on **Ōmi Province (modern Shiga Prefecture)** around Lake Biwa (`1568–1582`), testing entity extraction, spatial indexing, and proximity/routing queries before scaling nationally.

## Repository Structure
```text
sengoku-spatial-graph/
├── scripts/
│   └── fetch_omi_castles.py   # Wikidata SPARQL extraction for Omi/Shiga castles
├── sql/
│   └── 01_init_schema.sql     # PostgreSQL + PostGIS/pgRouting schema & GIST indexes
├── data/
│   ├── raw/                   # Unmodified Wikidata SPARQL exports
│   └── processed/             # Cleaned, boundary-filtered, and clan-attributed datasets
└── requirements.txt
