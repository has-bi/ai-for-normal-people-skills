"""Check every skill folder before packaging.

Rules (Claude.ai upload): SKILL.md exists, frontmatter has name + description,
name matches folder, name has no reserved word (claude, anthropic),
description <= 200 characters.
"""
import pathlib
import re
import sys

MAX_DESC = 200
RESERVED = ("claude", "anthropic")
root = pathlib.Path(__file__).resolve().parent.parent / "skills"
errors = []

for folder in sorted(p for p in root.iterdir() if p.is_dir()):
    skill = folder / "SKILL.md"
    if not skill.exists():
        errors.append(f"{folder.name}: SKILL.md missing")
        continue
    text = skill.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        errors.append(f"{folder.name}: frontmatter missing")
        continue
    fields = dict(
        line.split(":", 1) for line in m.group(1).splitlines() if ":" in line
    )
    name = fields.get("name", "").strip()
    desc = fields.get("description", "").strip()
    if name != folder.name:
        errors.append(f"{folder.name}: name '{name}' does not match folder")
    for word in RESERVED:
        if word in name.lower():
            errors.append(f"{folder.name}: name contains reserved word '{word}'")
    if not desc:
        errors.append(f"{folder.name}: description missing")
    elif len(desc) > MAX_DESC:
        errors.append(f"{folder.name}: description {len(desc)} chars (max {MAX_DESC})")
    for ref in re.findall(r"`(references/[^`]+)`", text):
        if not (folder / ref).exists() and not ref.endswith("curated-skills.md"):
            errors.append(f"{folder.name}: referenced file {ref} missing")
    print(f"{folder.name}: description {len(desc)} chars")

if errors:
    print("\n".join(errors))
    sys.exit(1)
print("OK")
