from pathlib import Path
import re

print("\n dsa solutions n")

topic = input("topic (e.g. arrays & hashing): ").strip()
problem_name = input("problem name (e.g. two sum): ").strip()
problem_number = input("problem number (e.g. 1): ").strip()

if not topic or not problem_name or not problem_number:
    print("error: all problem details are required.")
    raise SystemExit

problem_number = problem_number.zfill(4)
slug = re.sub(r"[^a-z0-9]+", "-", problem_name.lower()).strip("-")

print("\nname your approach however you like!")
print("examples: brute, better, optimal, optimal-2, brute-v2")

approach = input("approach name: ").strip().lower()
approach = re.sub(r"[^a-z0-9]+", "-", approach).strip("-")

if not approach:
    print("error: approach name is required.")
    raise SystemExit

language = input("language (cpp/python): ").strip().lower()

extensions = {
    "cpp": "cpp",
    "python": "py"
}

if language not in extensions:
    print("error: choose cpp or python.")
    raise SystemExit

filename = f"{problem_number}-{slug}-{approach}.{extensions[language]}"

folder = Path(topic)
folder.mkdir(parents=True, exist_ok=True)

filepath = folder / filename

# never overwrite an existing solution
if filepath.exists():
    print(f"\na file with this name already exists: {filepath}")
    print("choose a different approach name.")
    raise SystemExit

print("\npaste your code below.")
print("type end on a new line when finished.\n")

lines = []

while True:
    try:
        line = input()
    except EOFError:
        print("\ninput ended unexpectedly. file not saved.")
        raise SystemExit

    if line == "END":
        break

    lines.append(line)

code = "\n".join(lines)

if not code.strip():
    print("empty code. file not saved.")
    raise SystemExit

filepath.write_text(code, encoding="utf-8")

print("\nsuccess!")
print("saved to:", filepath)
