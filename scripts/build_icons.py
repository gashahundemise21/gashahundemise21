"""Build the tool logos in assets/icons from Devicon (MIT licence).

Each logo sits on a light tile so that black marks such as Next.js and Express
stay visible in GitHub's dark theme. Run: python scripts/build_icons.py
"""
import re
import urllib.request
from pathlib import Path

DEVICON = "https://raw.githubusercontent.com/devicons/devicon/v2.17.0"
OUT = Path(__file__).resolve().parent.parent / "assets" / "icons"

# file name: (label, Devicon folder, Devicon variant)
ICONS = {
    "python": ("Python", "python", "original"),
    "typescript": ("TypeScript", "typescript", "original"),
    "javascript": ("JavaScript", "javascript", "original"),
    "c": ("C", "c", "original"),
    "cplusplus": ("C++", "cplusplus", "original"),
    "tensorflow": ("TensorFlow", "tensorflow", "original"),
    "pytorch": ("PyTorch", "pytorch", "original"),
    "keras": ("Keras", "keras", "original"),
    "opencv": ("OpenCV", "opencv", "original"),
    "scikitlearn": ("scikit-learn", "scikitlearn", "original"),
    "numpy": ("NumPy", "numpy", "original"),
    "pandas": ("Pandas", "pandas", "original"),
    "react": ("React", "react", "original"),
    "nextjs": ("Next.js", "nextjs", "original"),
    "tailwindcss": ("Tailwind CSS", "tailwindcss", "original"),
    "django": ("Django", "django", "plain"),
    "fastapi": ("FastAPI", "fastapi", "original"),
    "nodejs": ("Node.js", "nodejs", "original"),
    "express": ("Express.js", "express", "original"),
    "postgresql": ("PostgreSQL", "postgresql", "original"),
    "mysql": ("MySQL", "mysql", "original"),
    "docker": ("Docker", "docker", "original"),
    "linux": ("Linux", "linux", "plain"),
    "githubactions": ("GitHub Actions", "githubactions", "original"),
    "pytest": ("PyTest", "pytest", "original"),
    "jest": ("Jest", "jest", "plain"),
}


def fetch(path):
    with urllib.request.urlopen(f"{DEVICON}/{path}", timeout=20) as response:
        return response.read().decode("utf-8")


def tile(label, source):
    """Nest a Devicon SVG, unchanged, inside a 48 px rounded tile."""
    root = re.search(r"<svg\b[^>]*>", source)
    view_box = re.search(r'viewBox="([^"]+)"', root.group(0))
    box = view_box.group(1) if view_box else "0 0 128 128"
    body = source[root.end():source.rindex("</svg>")].strip()
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
        f'width="48" height="48" viewBox="0 0 48 48" role="img" aria-label="{label}"><title>{label}</title>'
        '<rect x=".5" y=".5" width="47" height="47" rx="10" fill="#fff" stroke="#d0d7de"/>'
        f'<svg x="9" y="9" width="30" height="30" viewBox="{box}">{body}</svg></svg>\n'
    )


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, (label, folder, variant) in ICONS.items():
        source = fetch(f"icons/{folder}/{folder}-{variant}.svg")
        (OUT / f"{name}.svg").write_text(tile(label, source), encoding="utf-8")
    (OUT / "LICENSE-devicon.txt").write_text(fetch("LICENSE"), encoding="utf-8")


if __name__ == "__main__":
    main()
