"""Search the pets from the terminal.

Examples:
    python3 find_pets.py
    python3 find_pets.py --type dog --children --animals --energy high
"""

import argparse

from assistant.pets import find_pets, load_pets


def main():
    parser = argparse.ArgumentParser(description="Find pets that suit an adopter.")
    parser.add_argument("--type", choices=["dog", "cat", "other"], help="kind of animal")
    parser.add_argument("--energy", choices=["low", "medium", "high"], help="energy level")
    parser.add_argument("--children", action="store_true", help="must be good with children")
    parser.add_argument("--animals", action="store_true", help="must be good with other animals")
    args = parser.parse_args()

    matches = find_pets(
        load_pets(),
        animal_type=args.type,
        energy=args.energy,
        has_children=args.children,
        has_animals=args.animals,
    )

    if not matches:
        print("No available pets match. Try removing a filter.")
        return

    print(f"{len(matches)} available:")
    for pet in matches:
        print(f"- {pet['name']}: {pet['breed']}, {pet['energy']} energy  (/pets/{pet['petId']})")


if __name__ == "__main__":
    main()
