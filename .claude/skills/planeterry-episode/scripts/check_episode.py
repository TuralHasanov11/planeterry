"""Check the countable rules for a Planeterry episode's texts.

Usage: python check_episode.py <episode folder>
"""
import re
import sys
from pathlib import Path

PROMPTS = {  # prompt file: its section in references.md
    "storyboard-prompt.txt": "Storyboard",
    "video-prompt.txt": "Video",
    "thumbnail-prompt.txt": "Thumbnail",
}
FILES = ["scenes.md", *PROMPTS, "references.md", "titles.txt", "summary.txt"]
VIDEO_PROMPT_LIMIT = 3200
TITLE_LIMIT = 55
SUMMARY_WORDS = 150
SECONDS = 30

REFERENCE = re.compile(r"@\w+(?:\.[A-Za-z]\w*)*")
SECTION = re.compile(r"^## (.+?)\s*$", re.MULTILINE)
SCENE = re.compile(r"^## Scene \d+.*\((\d+)\s*[–-]\s*(\d+) seconds\)", re.MULTILINE)
TITLE = re.compile(r"^[1-9]\. (.+)$", re.MULTILINE)
RECOMMENDED = re.compile(r"^Recommended: [1-3] - \S", re.MULTILINE)
CHANNEL = re.compile(r"https://www\.(?:youtube|instagram)\.com/[^\s)\]]+")


def check_episode(folder: Path, readme: Path) -> list[str]:
    """Return one plain-language problem per broken rule."""
    texts = {
        name: (folder / name).read_text(encoding="utf-8")
        for name in FILES
        if (folder / name).is_file()
    }
    problems = [f"{name} is missing" for name in FILES if name not in texts]
    if "scenes.md" in texts:
        problems += check_scenes(texts["scenes.md"])
    if "video-prompt.txt" in texts:
        problems += check_video_prompt(texts["video-prompt.txt"])
    if "references.md" in texts:
        problems += check_references(texts)
    if "titles.txt" in texts:
        problems += check_titles(texts["titles.txt"])
    if "summary.txt" in texts:
        problems += check_summary(texts["summary.txt"], readme.read_text(encoding="utf-8"))
    return problems


def check_references(texts: dict[str, str]) -> list[str]:
    _, *parts = SECTION.split(texts["references.md"])
    sections = dict(zip(parts[::2], parts[1::2]))
    problems = []
    for name, section in PROMPTS.items():
        if name not in texts:
            continue
        used = set(REFERENCE.findall(texts[name]))
        listed = set(REFERENCE.findall(sections.get(section, "")))
        for reference in sorted(used - listed):
            problems.append(f"{name} uses {reference}, but references.md doesn't list it under {section}")
        for reference in sorted(listed - used):
            problems.append(f"references.md lists {reference} under {section}, but {name} doesn't use it")
    return problems


def check_scenes(text: str) -> list[str]:
    times = [(int(start), int(end)) for start, end in SCENE.findall(text)]
    if not times:
        return ["scenes.md has no headings like '## Scene 1 — Name (0–5 seconds)'"]
    problems = []
    expected = 0
    for number, (start, end) in enumerate(times, 1):
        if start != expected:
            problems.append(f"scenes.md: scene {number} starts at {start}, expected {expected}")
        if end <= start:
            problems.append(f"scenes.md: scene {number} ends at {end}, before it starts")
        expected = end
    if expected != SECONDS:
        problems.append(f"scenes.md: the last scene ends at {expected}, expected {SECONDS}")
    return problems


def check_video_prompt(text: str) -> list[str]:
    problems = []
    if len(text) >= VIDEO_PROMPT_LIMIT:
        problems.append(
            f"video-prompt.txt has {len(text)} characters, must be under {VIDEO_PROMPT_LIMIT}"
        )
    for needed in ("9:16", "30-second"):
        if needed not in text:
            problems.append(f"video-prompt.txt doesn't say {needed}")
    return problems


def check_titles(text: str) -> list[str]:
    titles = [title.strip() for title in TITLE.findall(text)]
    problems = []
    if len(titles) != 3:
        problems.append(f"titles.txt has {len(titles)} titles, needs 3 titles")
    for title in titles:
        if len(title) >= TITLE_LIMIT:
            problems.append(
                f"titles.txt: '{title}' has {len(title)} characters, must be under {TITLE_LIMIT}"
            )
    if not RECOMMENDED.search(text):
        problems.append("titles.txt needs a line like 'Recommended: 2 - reason'")
    return problems


def check_summary(text: str, readme: str) -> list[str]:
    problems = []
    words = len(text.split())
    if words > SUMMARY_WORDS:
        problems.append(f"summary.txt has {words} words, the most is {SUMMARY_WORDS}")
    for link in sorted({link.rstrip("/") for link in CHANNEL.findall(readme)}):
        if link not in text:
            problems.append(f"summary.txt is missing the link {link}")
    return problems


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__.strip())
        return 2
    sys.stdout.reconfigure(encoding="utf-8")
    folder = Path(sys.argv[1]).resolve()
    root = next((parent for parent in folder.parents if (parent / ".git").exists()), None)
    if not folder.is_dir() or root is None:
        print(f"{folder} is not an episode folder inside the repository")
        return 1
    problems = check_episode(folder, root / "README.md")
    print("\n".join(problems) or "OK")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
