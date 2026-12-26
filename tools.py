#Imports & Folder Paths
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
INBOX_DIR = BASE_DIR / "inbox"
OUTPUT_DIR = BASE_DIR / "output"

#Path Guard
def _safe_path(root: Path, filename: str) -> Path:
    """Block path traversal so the agent cannot escape inbox/ or output/ ."""
    target = (root / filename).resolve()
    if not target.is_relative_to(root.resolve()):
        raise ValueError("Access otside the allowed folder is blocked.")
    return target

#Discovering Notes
def list_files() -> list[str]:
    """List note files inside inbox/."""
    INBOX_DIR.mkdir(parents=True, exist_ok=True)
    return sorted(
        p.name for p in INBOX_DIR.iterdir() if p.is_file and not p.name.startswith(".")
    )

#Reading a Note
def read_file(filename: str) -> str:
    """Read a text or Markdown file from inbox/."""
    path = _safe_path(INBOX_DIR, filename)
    if not path.exists() or not path.is_file():
        return f"Error: '{filename}' was not found in inbox/."
    return path.read_text(encoding="utf-8")

#Saving the Output
def write_summary(filename: str, content: str) -> str:
    """Save a Markdown summary or checklist inside output/."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    safe_name = Path(filename).name
    if not safe_name.endswith(".md"):
        safe_name = f"{safe_name}.md"
    path = _safe_path(OUTPUT_DIR, safe_name)
    path.write_text(content, encoding="utf-8")
    return f"Saved output/{safe_name} ({len(content)} characters)."

