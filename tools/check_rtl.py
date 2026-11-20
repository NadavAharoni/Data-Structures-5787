# Report Hebrew lines in Markdown that render badly in RTL:
# - lines that start with a Latin letter (GitHub then lays out the whole paragraph left to right);
#   ending with a Latin word is fine when the paragraph starts in Hebrew;
# - inline `code` that does not start with a letter or ends with a bracket, e.g. `(400, 300, 3)`:
#   the browser reorders it right to left. Write it as <code dir="ltr">(400, 300, 3)</code>.
# Lines inside code fences and table rows are skipped, and so are lines listed in tools/rtl_checked.txt
# (flagged lines that were checked on github.com and display correctly).
# Usage: python tools/check_rtl.py exercises.md   (one .md file, or a folder: checks all .md files in it)
import pathlib
import re
import sys

HEBREW = re.compile('[֐-׿]')
LATIN = re.compile('[A-Za-z]')

checked = set()     # (file name, stripped line text)
checked_file = pathlib.Path(__file__).with_name("rtl_checked.txt")
if checked_file.exists():
    for entry in checked_file.read_text(encoding="utf-8").splitlines():
        if entry.strip() and not entry.startswith("#"):
            name, _, text = entry.partition(": ")
            checked.add((name.strip(), text.strip()))

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
for path in [root] if root.is_file() else sorted(root.rglob("*.md")):
    if ".git" in path.parts:
        continue
    in_fence = False
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        text = line.strip()
        if text.startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence or not text or text.startswith("|") or not HEBREW.search(text):
            continue
        if (path.name, text) in checked:
            continue
        for code in re.findall(r"`([^`]+)`", text):
            if not re.match(r"[A-Za-z_]", code) or code[-1] in ")]}":
                print(f"{path}:{number}: inline code needs <code dir=\"ltr\">: {code}")
        text = re.sub(r"^(#+|[-*]|\d+\.)\s*", "", text)        # list / heading markers
        text = text.replace("**", "")
        text = re.sub(r"<[^>]+>", "", text)                      # HTML tags
        text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)    # keep link text only
        strong = [c for c in text if HEBREW.match(c) or LATIN.match(c)]
        if strong and LATIN.match(strong[0]):
            print(f"{path}:{number}: {line.strip()}")
