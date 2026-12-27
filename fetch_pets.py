"""Download the current pets from the adoption app into data/pets.json.

Use the address of the Django API, not the React site:
    python3 fetch_pets.py https://YOUR-API.onrender.com

Render's free server can take about a minute to wake up, so this waits.
"""

import json
import sys
from urllib.request import urlopen

from assistant.pets import PETS_FILE, find_conflicts


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 fetch_pets.py https://YOUR-API.onrender.com")

    url = sys.argv[1].rstrip("/") + "/api/pets/"
    print(f"Downloading {url} (this can take a minute)")
    with urlopen(url, timeout=120) as response:
        if "json" not in response.headers.get("Content-Type", ""):
            sys.exit("That address did not return pet data. Is it the API address?")
        pets = json.load(response)

    PETS_FILE.write_text(json.dumps(pets, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Saved {len(pets)} pets to {PETS_FILE}")

    for pet in find_conflicts(pets):
        print(f"Check {pet['name']}: marked available, but the news says adopted.")


if __name__ == "__main__":
    main()
