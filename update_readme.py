from pathlib import Path

import matplotlib.pyplot as plt

# Use the folder containing this script, even if it is run from elsewhere.
root = Path(__file__).resolve().parent

python_folders = {
    "easy": root / "easy",
    "medium": root / "medium",
    "hard": root / "hard",
}

counts = {
    label: (
        sum(1 for _ in folder.rglob("*.py"))
        if folder.exists()
        else 0
    )
    for label, folder in python_folders.items()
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

# Create a static PNG pie chart.
labels = ["Easy", "Medium", "Hard", "Database"]
values = [
    counts["easy"],
    counts["medium"],
    counts["hard"],
    counts["database"],
]
colors = ["#38BDF8", "#6366F1", "#F59E0B", "#14B8A6"]

fig, ax = plt.subplots(figsize=(4, 3), facecolor="white")
ax.pie(
    values,
    labels=labels,
    autopct="%1.0f%%",
    startangle=90,
    colors=colors,
    wedgeprops={"edgecolor": "white", "linewidth": 2},
)
ax.set_title("Solved Problems by Category")
ax.axis("equal")
fig.savefig(root / "progress_pie.png", dpi=160, bbox_inches="tight")
plt.close(fig)

# Update the README section between the markers.
readme_path = root / "README.md"
readme = readme_path.read_text()

start = "<!-- solution-counts-start -->"
end = "<!-- solution-counts-end -->"

if start not in readme or end not in readme:
    raise ValueError(
        "README.md must contain <!-- solution-counts-start --> "
        "and <!-- solution-counts-end --> markers."
    )

summary = (
    "| Metric | Current |\n"
    "| :--- | :---: |\n"
    f"| **Total Solved** | {total} |\n"
    f"| **Easy** | {counts['easy']} |\n"
    f"| **Medium** | {counts['medium']} |\n"
    f"| **Hard** | {counts['hard']} |\n"
    f"| **Database** | {counts['database']} |\n\n"
    "![Solved Problems by Category](progress_pie.png)"
)

before, rest = readme.split(start, 1)
_, after = rest.split(end, 1)

readme_path.write_text(f"{before}{start}\n{summary}\n{end}{after}")
print("README counts and static chart updated.")