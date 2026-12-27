"""Run with: python3 -m unittest"""

import unittest

from assistant.pets import find_conflicts, find_pets, load_pets


def make_pet(name, **changes):
    """Make a pet for a test. Pass only the fields that the test cares about."""
    pet = {
        "name": name,
        "animalType": "dog",
        "availability": "available",
        "energy": "medium",
        "goodWithChildren": 1,
        "goodWithAnimals": 1,
        "newsItem": "",
    }
    pet.update(changes)
    return pet


def names(pets):
    return [pet["name"] for pet in pets]


class FindPetsTests(unittest.TestCase):
    def test_leaves_out_pets_that_are_not_available(self):
        pets = [
            make_pet("Yes"),
            make_pet("Pending", availability="pending"),
            make_pet("Adopted", availability="adopted"),
        ]
        self.assertEqual(names(find_pets(pets)), ["Yes"])

    def test_filters_by_type_and_energy(self):
        pets = [
            make_pet("Match", animalType="cat", energy="low"),
            make_pet("Wrong type", energy="low"),
            make_pet("Wrong energy", animalType="cat", energy="high"),
        ]
        self.assertEqual(names(find_pets(pets, animal_type="cat", energy="low")), ["Match"])

    def test_leaves_out_pets_that_are_not_safe_for_the_home(self):
        pets = [
            make_pet("Match"),
            make_pet("No children", goodWithChildren=0),
            make_pet("No animals", goodWithAnimals=0),
        ]
        self.assertEqual(names(find_pets(pets, has_children=True, has_animals=True)), ["Match"])

    def test_returns_nothing_when_no_pet_matches(self):
        self.assertEqual(find_pets([make_pet("Dog")], animal_type="cat"), [])

    def test_finds_available_pets_whose_news_says_adopted(self):
        pets = [make_pet("Conflict", newsItem="Has been adopted."), make_pet("Fine")]
        self.assertEqual(names(find_conflicts(pets)), ["Conflict"])

    def test_the_saved_data_has_no_conflicts(self):
        self.assertEqual(names(find_conflicts(load_pets())), [])


if __name__ == "__main__":
    unittest.main()
