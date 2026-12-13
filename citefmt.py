import argparse
import json
import sys

def format_citation(entry: dict, style: str = "APA") -> str:
    a = entry.get("author", "Unknown Author")
    y = entry.get("year", "n.d.")
    t = entry.get("title", "Untitled Work")
    v = entry.get("venue", "Independent")
    r = f" {entry['ref']}" if entry.get("ref") else ""
    s = style.upper()
    if s == "MLA":
        return f'{a}. "{t}." {v}, {y}.{r}'
    if s == "CHICAGO":
        return f'{a}. "{t}." {v} ({y}).{r}'
    if s == "IEEE":
        return f'{a}, "{t}," {v}, {y}.{r}'
    return f"{a} ({y}). {t}. {v}.{r}"

def main():
    p = argparse.ArgumentParser(description="Format JSON citation entries into APA/MLA/Chicago/IEEE offline.")
    p.add_argument("json_file", help="Path to JSON list of citation objects")
    p.add_argument("--style", default="APA", choices=["APA", "MLA", "Chicago", "IEEE"])
    args = p.parse_args()
    with open(args.json_file, "r", encoding="utf-8") as f:
        entries = json.load(f)
    for item in entries:
        print(format_citation(item, args.style))

if __name__ == "__main__":
    sys.exit(main())
