import requests
import json
import time
from collections import Counter

TOTAL_SPECIES = 50  # begin met 100 ivm API calls
OUTPUT_FILE = "enriched_species_dataset.json"

GBIF_SPECIES_URL = "https://api.gbif.org/v1/species/search"
GBIF_OCC_URL = "https://api.gbif.org/v1/occurrence/search"
WIKIDATA_URL = "https://www.wikidata.org/w/api.php"

HEADERS = {"User-Agent": "BiodiversityPipeline/1.0"}


CONTINENT_MAP = {
    "NL": "Europe", "DE": "Europe", "FR": "Europe",
    "US": "North America", "CA": "North America",
    "BR": "South America", "AR": "South America",
    "CN": "Asia", "IN": "Asia", "ID": "Asia",
    "AU": "Australia",
    "ZA": "Africa", "KE": "Africa",
}


def fetch_species(offset):
    params = {
        "rank": "SPECIES",
        "status": "ACCEPTED",
        "limit": 50,
        "offset": offset
    }
    r = requests.get(GBIF_SPECIES_URL, params=params, headers=HEADERS)
    r.raise_for_status()
    return r.json()


def get_continent(gbif_id):
    params = {
        "taxonKey": gbif_id,
        "limit": 50
    }
    r = requests.get(GBIF_OCC_URL, params=params, headers=HEADERS)
    if r.status_code != 200:
        return None

    data = r.json().get("results", [])
    countries = [rec.get("countryCode") for rec in data if rec.get("countryCode")]

    continents = [CONTINENT_MAP.get(c) for c in countries if c in CONTINENT_MAP]

    if not continents:
        return None

    most_common = Counter(continents).most_common(1)[0][0]
    return most_common


def fetch_wikidata(scientific_name):
    params = {
        "action": "wbsearchentities",
        "search": scientific_name,
        "language": "en",
        "format": "json"
    }

    r = requests.get(WIKIDATA_URL, params=params)
    if r.status_code != 200:
        return {}

    results = r.json().get("search", [])
    if not results:
        return {}

    entity_id = results[0]["id"]

    entity_url = f"https://www.wikidata.org/wiki/Special:EntityData/{entity_id}.json"
    r2 = requests.get(entity_url)
    if r2.status_code != 200:
        return {}

    entity = r2.json()["entities"][entity_id]

    labels = entity.get("labels", {})
    claims = entity.get("claims", {})

    name_nl = labels.get("nl", {}).get("value")

    def extract_quantity(prop):
        if prop not in claims:
            return None
        try:
            return claims[prop][0]["mainsnak"]["datavalue"]["value"]["amount"]
        except:
            return None

    length = extract_quantity("P2043")  # length
    lifespan = extract_quantity("P2250")  # lifespan

    return {
        "name_nl": name_nl,
        "typical_length": length,
        "max_lifespan": lifespan
    }


def build_entry(sp):
    scientific_name = sp.get("canonicalName")
    gbif_id = sp.get("key")

    wikidata = fetch_wikidata(scientific_name)
    continent = get_continent(gbif_id)

    return {
        "scientific_name": scientific_name,
        "kingdom": sp.get("kingdom"),
        "phylum": sp.get("phylum"),
        "class": sp.get("class"),
        "order": sp.get("order"),
        "family": sp.get("family"),
        "genus": sp.get("genus"),
        "category": sp.get("class"),
        "continent": continent,
        "name_nl": wikidata.get("name_nl"),
        "typical_length_m": wikidata.get("typical_length"),
        "max_lifespan_years": wikidata.get("max_lifespan"),
        "gbif_id": gbif_id
    }


def main():
    dataset = []
    offset = 0

    print("Building enriched biodiversity dataset...")

    while len(dataset) < TOTAL_SPECIES:
        species_batch = fetch_species(offset)

        for sp in species_batch.get("results", []):
            if sp.get("canonicalName") and sp.get("class"):
                entry = build_entry(sp)
                dataset.append(entry)

                print(f"Added: {entry['scientific_name']}")

                if len(dataset) >= TOTAL_SPECIES:
                    break

                time.sleep(0.7)

        offset += 50

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(dataset, f, indent=2, ensure_ascii=False)

    print(f"\n✅ Generated {len(dataset)} enriched species")
    print(f"📁 Saved to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()