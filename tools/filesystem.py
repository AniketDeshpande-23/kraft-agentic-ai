from pathlib import Path

OUTPUT_DIR = Path("outputs")
OUTPUT_DIR.mkdir(exist_ok=True)

def save_file(name: str, content: str) -> str:
    path = OUTPUT_DIR / name
    path.write_text(content)
    return str(path)
