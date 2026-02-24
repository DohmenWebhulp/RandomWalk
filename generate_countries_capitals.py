import requests
import json
from datetime import datetime

OUTPUT_FILE = "countries_with_capitals.json"

def fetch_countries():
    url = (
        "https://restcountries.com/v3.1/all"
        "?fields=name,capital,cca2,cca3,region,subregion,timezones,capitalInfo"
    )

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.HTTPError as e:
        print(f"HTTP Error: {e}")
        raise
    except requests.exceptions.RequestException as e:
        print(f"Request failed: {e}")
        raise

def normalize_country(country):
    name = country.get("name", {}).get("common")
    
    capital_list = country.get("capital", [])
    capital = capital_list[0] if capital_list else None

    iso2 = country.get("cca2")
    iso3 = country.get("cca3")

    region = country.get("region")
    subregion = country.get("subregion")
    translations = country.get("translations", {}).get("nld", {}).get("common")

    latlng = None
    capital_info = country.get("capitalInfo", {})
    if "latlng" in capital_info:
        coords = capital_info["latlng"]
        if len(coords) == 2:
            latlng = {
                "latitude": coords[0],
                "longitude": coords[1]
            }

    timezones = country.get("timezones", [])

    return {
        "country": name,
        "capital": capital,
        "iso2": iso2,
        "iso3": iso3,
        "region": region,
        "subregion": subregion,
        "capital_coordinates": latlng,
        "timezones": timezones,
        "translations": translations
    }

def main():
    print("Fetching country data...")
    countries_raw = fetch_countries()

    print(f"Processing {len(countries_raw)} countries...")
    processed = [normalize_country(c) for c in countries_raw]

    # Sort alphabetically
    processed.sort(key=lambda x: x["country"] or "")

    metadata = {
        "generated_at": datetime.now().isoformat() + "Z",
        "country_count": len(processed),
        "source": "https://restcountries.com/"
    }

    output = {
        "metadata": metadata,
        "countries": processed
    }

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(output, f, indent=2, ensure_ascii=False)

    print(f"Dataset saved to {OUTPUT_FILE}")
    print(f"Total countries: {len(processed)}")

if __name__ == "__main__":
    main()