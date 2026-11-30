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


def update_readme():
    problems = json.loads(
        METADATA.read_text(encoding="utf-8")
    )

    categories = {}
    completed = []

    for problem_id, info in problems.items():
        category = info["category"]

        stats = categories.setdefault(
            category, {"total": 0, "solved": 0}
        )
        stats["total"] += 1

        submissions = sorted(
            (SOURCE / problem_id).glob("*.py")
        )

        if submissions:
            stats["solved"] += 1
            completed.append((info, submissions))

    total = len(problems)
    solved = len(completed)
    percentage = 100 * solved / total if total else 0

    readme = [
        "# NeetCode 150 — Python",
        "",
        "A collection of Python solutions for",
        "data structures, algorithms and",
        "technical interview preparation.",
        "",
        "## Overall Progress",
        "",
        f"**{solved}/{total} problems solved ({percentage:.2f}%)**",
        "",
        "## Progress by Category",
        "",
        "| Category | Solved | Total | Progress |",
        "|---|---:|---:|---:|",
    ]

    for category, stats in sorted(categories.items()):
        name = category.split("-", 1)[-1]
        name = name.replace("-", " ").title()

        count = stats["solved"]
        maximum = stats["total"]
        progress = 100 * count / maximum

        readme.append(
            f"| {name} | {count} | {maximum} "
            f"| {progress:.1f}% |"
        )

    readme.extend([
        "",
        "## Completed Problems",
        "",
        "| Problem | Difficulty | Approach | Time | Space |",
        "|---|---|---|---|---|",
    ])

    for info, submissions in completed:
        path = (
            f"solutions/{info['category']}/{info['slug']}"
        )

        for submission in submissions:
            details = info.get("submissions", {}).get(
                submission.name, {}
            )

            approach = details.get("approach", "Unclassified")
            time = details.get("time", "Pending")
            space = details.get("space", "Pending")

            readme.append(
                f"| [{info['name']}]({path}) "
                f"| {info['difficulty']} "
                f"| {approach} | {time} | {space} |"
            )

    readme.extend([
        "",
        "## Automation",
        "",
        "Solutions are synchronized from NeetCode",
        "and organized automatically using Python",
        "and GitHub Actions.",
        "",
        "Complexity analysis is manually verified.",
        "",
    ])

    (ROOT / "README.md").write_text(
        "\n".join(readme),
        encoding="utf-8"
    )

    print(f"Progress: {solved}/{total}")


if __name__ == "__main__":
    organize()
    update_readme()
