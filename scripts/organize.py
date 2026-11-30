import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

SOURCE = ROOT / "Data Structures & Algorithms"
DESTINATION = ROOT / "solutions"
METADATA = ROOT / "scripts" / "problems.json"


def organize():
    with METADATA.open(encoding="utf-8") as file:
        problems = json.load(file)

    for problem_id, info in problems.items():
        source_dir = SOURCE / problem_id

        if not source_dir.is_dir():
            continue

        target_dir = (
            DESTINATION
            / info["category"]
            / info["slug"]
        )

        target_dir.mkdir(parents=True, exist_ok=True)

        readme = [
            f"# {info['name']}",
            "",
            f"Difficulty: {info['difficulty']}",
            "",
            "## Solutions",
            "",
            "| Approach | Solution | Time | Space |",
            "|---|---|---|---|",
        ]

        for submission in sorted(source_dir.glob("*.py")):
            details = info.get("submissions", {}).get(
                submission.name, {}
            )

            filename = details.get(
                "filename", submission.name
            )

            shutil.copy2(
                submission, target_dir / filename
            )

            approach = details.get("approach", "Unclassified")
            time = details.get("time", "Pending")
            space = details.get("space", "Pending")

            readme.append(
                f"| {approach} | [{filename}]({filename}) "
                f"| {time} | {space} |"
            )

        (target_dir / "README.md").write_text(
            "\n".join(readme) + "\n",
            encoding="utf-8"
        )

        print(f"Organized: {info['name']}")


if __name__ == "__main__":
    organize()
