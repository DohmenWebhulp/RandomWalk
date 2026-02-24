import requests
import json
import time

INPUT_FILE = "countries_with_capitals.json"
OUTPUT_FILE = "countries_with_capitals_nl.json"

TRANSLATE_URL = "https://libretranslate.de/translate"


def translate_text(text, source="en", target="nl"):
    if not text:
        return text

    payload = {
        "q": text,
        "source": source,
        "target": target,
        "format": "text"
    }

    response = requests.post(TRANSLATE_URL, json=payload, timeout=30)
    response.raise_for_status()
    return response.json()["translatedText"]


def main():
    with open(INPUT_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)

    countries = data["countries"]

    for i, country in enumerate(countries, start=1):
        print(f"[{i}/{len(countries)}] Translating {country['country']}...")

        # Vertaal land
        country["country_nl"] = translate_text(country["country"])

        # Vertaal hoofdstad
        if country.get("capital"):
            country["capital_nl"] = translate_text(country["capital"])
        else:
            country["capital_nl"] = None

        # kleine delay om rate-limits te voorkomen
        time.sleep(0.5)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    print(f"\n✅ Translation complete. Saved to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()