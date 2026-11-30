import json
import re
from pathlib import Path
from urllib.request import urlopen
from urllib.parse import urlparse

URL = (
    "https://raw.githubusercontent.com/"
    "krmanik/Anki-NeetCode/main/"
    "neetcode-150-list.json"
)

PATH = Path(__file__).parent / "problems.json"


def slugify(text):
    return re.sub(
        r"[^a-z0-9]+", "-", text.lower()
    ).strip("-")


def main():
    with urlopen(URL, timeout=30) as response:
        catalog = json.load(response)

    existing = json.loads(
        PATH.read_text(encoding="utf-8")
    )

    problems = {}

    for index, (category, entries) in enumerate(
        catalog.items(), start=1
    ):
        folder = f"{index:02d}-{slugify(category.replace('&', 'and'))}"

        for name, info in entries.items():
            problem_id = urlparse(
                info["nurl"]
            ).path.strip("/").split("/")[-1]

            slug = urlparse(
                info["url"]
            ).path.strip("/").split("/")[-1]

            problems[problem_id] = {
                "name": name,
                "slug": slug,
                "category": folder,
                "difficulty": info["difficulty"],
                "submissions": {}
            }

            if problem_id in existing:
                problems[problem_id].update(
                    existing[problem_id]
                )

    if len(problems) != 150:
        raise ValueError(
            f"Expected 150 problems, found {len(problems)}"
        )

    if not existing.keys() <= problems.keys():
        raise ValueError("Existing problem missing from catalog")

    PATH.write_text(
        json.dumps(problems, indent=4) + "\n",
        encoding="utf-8"
    )

    print(f"Imported {len(problems)} problems")


if __name__ == "__main__":
    main()
