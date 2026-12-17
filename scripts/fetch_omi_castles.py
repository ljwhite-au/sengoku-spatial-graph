import argparse
import csv
import requests

SPARQL_ENDPOINT = "https://query.wikidata.org/sparql"

QUERY = """
SELECT DISTINCT ?castle ?castleLabel ?jaLabel ?typeLabel ?lat ?lon ?inception ?dissolved WHERE {
  ?castle wdt:P31/wdt:P279* wd:Q23413;
          p:P625 ?coordStatement.

  ?coordStatement ps:P625 ?coord;
                  psv:P625 [
                    wikibase:geoLatitude ?lat;
                    wikibase:geoLongitude ?lon
                  ].

  # Bounding box covering Omi Province / Shiga Prefecture
  FILTER(?lat >= 34.75 && ?lat <= 35.75 && ?lon >= 135.75 && ?lon <= 136.50)

  OPTIONAL {
    ?castle wdt:P31 ?type.
    FILTER(?type != wd:Q23413)
  }
  OPTIONAL { ?castle rdfs:label ?jaLabel FILTER(LANG(?jaLabel) = "ja") }
  OPTIONAL { ?castle wdt:P571 ?inception }
  OPTIONAL { ?castle wdt:P576 ?dissolved }

  SERVICE wikibase:label { bd:serviceParam wikibase:language "en". }
}
ORDER BY ?castleLabel
"""

def fetch_castles(output_csv):
    headers = {
        "User-Agent": "SengokuSpatialGraphMVP/0.1 (https://github.com/u6i5unt/sengoku-spatial-graph)",
        "Accept": "application/sparql-results+json"
    }
    resp = requests.get(SPARQL_ENDPOINT, params={"query": QUERY}, headers=headers, timeout=60)
    resp.raise_for_status()
    rows = resp.json()["results"]["bindings"]

    seen = {}
    for r in rows:
        qid = r["castle"]["value"].split("/")[-1]
        if qid not in seen:
            seen[qid] = {
                "wikidata_qid": qid,
                "name_en": r.get("castleLabel", {}).get("value", ""),
                "name_ja": r.get("jaLabel", {}).get("value", ""),
                "castle_type": r.get("typeLabel", {}).get("value", "Japanese castle"),
                "latitude": float(r["lat"]["value"]),
                "longitude": float(r["lon"]["value"]),
                "inception_date": r.get("inception", {}).get("value", "")[:10],
                "dissolved_date": r.get("dissolved", {}).get("value", "")[:10],
            }

    fieldnames = [
        "wikidata_qid", "name_en", "name_ja", "castle_type",
        "latitude", "longitude", "inception_date", "dissolved_date"
    ]
    with open(output_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(seen.values())

    print(f"Wrote {len(seen)} unique Omi/Shiga castles to {output_csv}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="data/raw/omi_sengoku_castles.csv")
    args = parser.parse_args()
    fetch_castles(args.output)
