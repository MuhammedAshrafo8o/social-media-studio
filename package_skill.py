from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

root = Path(__file__).resolve().parent
skill = root / "social-media-studio"
entry = (skill / "SKILL.md").read_text(encoding="utf-8")
if not entry.startswith("---\nname: social-media-studio\ndescription: ") or "\n---\n" not in entry:
    raise ValueError("Check skill metadata")
files = [skill / "SKILL.md"]
for folder in ("references", "scripts", "templates"):
    for path in sorted((skill / folder).iterdir()):
        if path.suffix in {".md", ".py", ".csv"} and not path.name.startswith("."):
            if path.is_symlink() or not path.is_file() or not path.stat().st_size:
                raise ValueError(path)
            if path.suffix == ".py":
                compile(path.read_bytes(), str(path), "exec")
            files.append(path)
import re
for ref in re.findall(r"(?:references|scripts|templates)/[a-z0-9_.-]+\.(?:md|py|csv)", entry):
    if skill / ref not in files:
        raise ValueError("Missing " + ref)
dest = root / "social-media-studio.zip"
with ZipFile(dest, "w", ZIP_DEFLATED) as out:
    for path in files:
        out.write(path, path.relative_to(root).as_posix())
with ZipFile(dest) as out:
    if out.testzip():
        raise ValueError("Invalid archive")
print("Packaged", len(files), "files")
