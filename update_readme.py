from pathlib import Path

folders = {
    "easy": "easy",
    "medium": "medium",
    "hard": "hard",
    "database_easy": "database/easy",
    "database_medium": "database/medium",
    "database_hard": "database/hard",
}

counts = {}

for label, folder in folders.items():
    folder_path = Path(folder)
    extension = "*.sql" if label.startswith("database_") else "*.py"

    files = folder_path.rglob(extension) if folder_path.exists() else []
    counts[label] = sum(
        1 for file in files if file.name.lower() != "setup.sql"
    )

total = sum(counts.values())

readme_path = Path("README.md")
readme = readme_path.read_text()

start = "<!-- solution-counts-start -->"
end = "<!-- solution-counts-end -->"

summary = (
    "| Metric | Current |\n"
    "| :--- | :---: |\n"
    f"| **Total Solved** | {total} |\n"
    f"| **Easy** | {counts['easy']} |\n"
    f"| **Medium** | {counts['medium']} |\n"
    f"| **Hard** | {counts['hard']} |\n"
    f"| **Database Easy** | {counts['database_easy']} |\n"
    f"| **Database Medium** | {counts['database_medium']} |\n"
    f"| **Database Hard** | {counts['database_hard']} |"
)

if start not in readme or end not in readme:
    raise ValueError(
        "README.md must contain <!-- solution-counts-start --> "
        "and <!-- solution-counts-end --> markers."
    )

before, rest = readme.split(start, 1)
_, after = rest.split(end, 1)

readme_path.write_text(f"{before}{start}\n{summary}\n{end}{after}")
print("README counts updated.")