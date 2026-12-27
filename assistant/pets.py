"""Load the pets and find the ones that suit an adopter.

This file knows nothing about AWS or AI. Later, the chatbot will call
find_pets() and only explain the pets that it returns.
"""

import json
from pathlib import Path

PETS_FILE = Path(__file__).resolve().parent.parent / "data" / "pets.json"


def load_pets(path=PETS_FILE):
    """Return every pet in the file as a list of dictionaries."""
    with open(path, encoding="utf-8") as file:
        return json.load(file)


def find_pets(pets, animal_type=None, energy=None, has_children=False, has_animals=False):
    """Return the available pets that match everything the adopter asked for.

    animal_type:  "dog", "cat" or "other". None means any type.
    energy:       "low", "medium" or "high". None means any level.
    has_children: True keeps only pets that are good with children.
    has_animals:  True keeps only pets that are good with other animals.
    """
    matches = []
    for pet in pets:
        if pet["availability"] != "available":
            continue
        if animal_type and pet["animalType"] != animal_type:
            continue
        if energy and pet["energy"] != energy:
            continue
        if has_children and not pet["goodWithChildren"]:
            continue
        if has_animals and not pet["goodWithAnimals"]:
            continue
        matches.append(pet)
    return matches


def find_conflicts(pets):
    """Return pets marked available whose news says they were adopted."""
    return [
        pet
        for pet in pets
        if pet["availability"] == "available"
        and "adopted" in (pet["newsItem"] or "").lower()
    ]
