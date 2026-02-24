import json
import random

OUTPUT_FILE = "animals_dataset.json"
TOTAL_ANIMALS = 200
random.seed(42)  # reproducible dataset


CATEGORIES = {
    "Mammal": {
        "length_range": (30, 300),
        "lifespan_range": (5, 80),
        "habitats": ["Forest", "Savanna", "Grassland", "Mountain", "Desert"],
    },
    "Bird": {
        "length_range": (10, 120),
        "lifespan_range": (3, 60),
        "habitats": ["Forest", "Wetlands", "Mountains", "Coastal"],
    },
    "Reptile": {
        "length_range": (15, 400),
        "lifespan_range": (5, 100),
        "habitats": ["Desert", "Tropical forest", "Wetlands"],
    },
    "Amphibian": {
        "length_range": (5, 40),
        "lifespan_range": (3, 20),
        "habitats": ["Wetlands", "Forest"],
    },
    "Fish": {
        "length_range": (5, 600),
        "lifespan_range": (2, 70),
        "habitats": ["Freshwater", "Ocean"],
    },
    "Insect": {
        "length_range": (1, 15),
        "lifespan_range": (1, 5),
        "habitats": ["Forest", "Grassland", "Wetlands"],
    }
}

CONTINENTS = [
    "Africa",
    "Asia",
    "Europe",
    "North America",
    "South America",
    "Australia",
    "Antarctica"
]

COMMON_NAMES = [
    "Fox", "Wolf", "Eagle", "Falcon", "Tiger", "Bear", "Frog", "Shark",
    "Lizard", "Panther", "Otter", "Heron", "Cobra", "Salmon", "Beetle",
    "Butterfly", "Crane", "Leopard", "Buffalo", "Hawk"
]

ADJECTIVES = [
    "Golden", "Striped", "Spotted", "Giant", "Dwarf", "Mountain",
    "Desert", "Arctic", "Red", "Blue", "Black", "White"
]

DUTCH_TRANSLATIONS = {
    "Fox": "Vos",
    "Wolf": "Wolf",
    "Eagle": "Arend",
    "Falcon": "Valk",
    "Tiger": "Tijger",
    "Bear": "Beer",
    "Frog": "Kikker",
    "Shark": "Haai",
    "Lizard": "Hagedis",
    "Panther": "Panter",
    "Otter": "Otter",
    "Heron": "Reiger",
    "Cobra": "Cobra",
    "Salmon": "Zalm",
    "Beetle": "Kever",
    "Butterfly": "Vlinder",
    "Crane": "Kraanvogel",
    "Leopard": "Luipaard",
    "Buffalo": "Buffel",
    "Hawk": "Havik"
}


def generate_scientific_name():
    genus = random.choice([
        "Panthera", "Canis", "Aquila", "Vulpes", "Rana",
        "Carcharodon", "Varanus", "Ursus", "Falco", "Salmo"
    ])
    species = random.choice([
        "magnus", "minor", "africanus", "europeus",
        "asiaticus", "australis", "borealis", "rubra"
    ])
    return f"{genus} {species}"


def generate_animal():
    category = random.choice(list(CATEGORIES.keys()))
    config = CATEGORIES[category]

    adjective = random.choice(ADJECTIVES)
    base_name = random.choice(COMMON_NAMES)

    name_en = f"{adjective} {base_name}"
    name_nl = f"{adjective} {DUTCH_TRANSLATIONS.get(base_name, base_name)}"

    length = random.randint(*config["length_range"])
    lifespan = random.randint(*config["lifespan_range"])
    habitat = random.choice(config["habitats"])
    continent = random.sample(CONTINENTS, k=random.randint(1, 2))

    return {
        "name_en": name_en,
        "name_nl": name_nl,
        "scientific_name": generate_scientific_name(),
        "category": category,
        "habitat": habitat,
        "continent": continent,
        "typical_length_cm": length,
        "max_lifespan_years": lifespan
    }


def main():
    animals = [generate_animal() for _ in range(TOTAL_ANIMALS)]

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(animals, f, indent=2, ensure_ascii=False)

    print(f"✅ Generated {TOTAL_ANIMALS} animals")
    print(f"📁 Saved to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()