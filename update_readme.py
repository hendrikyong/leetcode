from pathlib import Path

# Use the folder containing this script, so it works from any terminal directory.
root = Path(__file__).resolve().parent

folders = {
    "easy": root / "easy",
    "medium": root / "medium",
    "hard": root / "hard",
}

counts = {
    label: sum(1 for _ in folder.rglob("*.py")) if folder.exists() else 0
    for label, folder in folders.items()
}

database_folder = root / "database"
counts["database"] = (
    sum(
        1
        for file in database_folder.rglob("*.sql")
        if file.name.lower() != "setup.sql"
    )
    if database_folder.exists()
    else 0
)

total = sum(counts.values())

readme_path = root / "README.md"
readme = readme_path.read_text()

start = "<!-- solution-counts-start -->"
end = "<!-- solution-counts-end -->"

if start not in readme or end not in readme:
    raise ValueError("README.md is missing the solution-counts markers.")

summary = (
    "| Metric | Current |\n"
    "| :--- | :---: |\n"
    f"| **Total Solved** | {total} |\n"
    f"| **Easy** | {counts['easy']} |\n"
    f"| **Medium** | {counts['medium']} |\n"
    f"| **Hard** | {counts['hard']} |\n"
    f"| **Database** | {counts['database']} |\n\n"
    "```mermaid\n"
    "pie title Solved Problems by Category\n"
    f'    "Easy" : {counts["easy"]}\n'
    f'    "Medium" : {counts["medium"]}\n'
    f'    "Hard" : {counts["hard"]}\n'
    f'    "Database" : {counts["database"]}\n'
    "```"
)

before, rest = readme.split(start, 1)
_, after = rest.split(end, 1)

readme_path.write_text(f"{before}{start}\n{summary}\n{end}{after}")
print("README counts and chart updated.")