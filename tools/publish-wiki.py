"""Copy reviewed documentation into a checked-out GitHub Wiki repository."""
from pathlib import Path
import re
import sys

source = Path(__file__).resolve().parents[1] / "docs" / "wiki"
target = Path(sys.argv[1])
assert (source / "Home.md").is_file() and (target / ".git").exists()
for path in source.glob("*.md"):
    text = path.read_text(encoding="utf-8")
    # On a GitHub Wiki page links refer to page names without extensions.
    text = re.sub(r"\]\(([\w-]+)\.md\)", r"](\1)", text)
    (target / path.name).write_text(text, encoding="utf-8")
