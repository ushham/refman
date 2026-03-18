"""
    Script to create note for each bib entry to keep track of reading notes
"""

import os
import bibtexparser
from pathlib import Path
from refman.xml_output import parse_authors

BIBFILE = "/Users/ohamilto/Documents/70_citations/refman_data/ref.bib"
OUTPUT_DIR = "/Users/ohamilto/Documents/05_notes/stats_nz/reading"

def safe_filename(s):
    s = s.replace(" ", "_")
    output = "".join(c for c in s if c.isalnum() or c in ("_", "-")).rstrip()
    if output[-1] == "_":
        output = output[:-1]
    return output

def first_author_lastname(authors):
    first_author = authors[0]
    last_name = first_author[-1]
    return last_name.replace(" ", "_")

def create_mds():
    with open(BIBFILE) as bibfile:
        bib_database = bibtexparser.load(bibfile)

    # Ensure output folder exists
    Path(OUTPUT_DIR).mkdir(exist_ok=True)

    for entry in bib_database.entries:
        entry_id = entry.get("ID", "unknown")
        title = entry.get("title", "No title")
        year = entry.get("year", "")
        journal = entry.get("journal", entry.get("booktitle", ""))
        entry_type = entry.get("ENTRYTYPE", "misc")

        authors = parse_authors(entry.get("author", "")) if "author" in entry else []

        # Build YAML frontmatter
        yaml_lines = [
            "---",
            f"id: {entry_id}",
            f"title: \"{title}\"",
            "authors:"
        ]

        for a in authors:
            yaml_lines.append(f"  - {a}")

        if year:
            yaml_lines.append(f"year: {year}")
        if journal:
            yaml_lines.append(f"journal: \"{journal}\"")

        yaml_lines.append(f"type: {entry_type}")
        yaml_lines.append("---\n")

        # Markdown body
        md_body = f"# {title}\n\n## Notes\n\n## Summary\n\n## Quotes\n"

        # Combine
        content = "\n".join(yaml_lines) + md_body

        # Write file
        filename = safe_filename(f"{first_author_lastname(authors)}_{year}_{title[:28]}") + ".md"
        filepath = os.path.join(OUTPUT_DIR, filename)

        if os.path.exists(filepath):
            continue

        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)

if __name__ == "__main__":
    create_mds()