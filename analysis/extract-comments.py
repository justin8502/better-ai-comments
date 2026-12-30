import re
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCE = os.path.join(ROOT, "examples")

TOKEN = re.compile(
    r"""
    (?P<comment>//[^\n]*|/\*.*?\*/)
  | "(?:\\.|[^"\\\n])*"
  | '(?:\\.|[^'\\\n])*'
  | `(?:\\.|[^`\\])*`
  | (?:^|(?<=[=(,:\[!&|?{};])|(?<=\breturn))[ \t]*
    /(?![/*])(?:\\.|\[(?:\\.|[^\]\\\n])*\]|[^/\\\n\[])+/
    """,
    re.VERBOSE | re.DOTALL | re.MULTILINE,
)


def main() -> None:
  if len(sys.argv) != 2:
    sys.exit("Usage: python analysis/extract-comments.py <name>")
  sys.stdout.reconfigure(encoding="utf-8")

  for folder in ("auto-comments", "manual-comments"):
    print("AUTO-GENERATED" if folder == "auto-comments" else "MANUAL")
    path = os.path.join(SOURCE, folder, f"{sys.argv[1]}.txt")
    with open(path, encoding="utf-8-sig") as file:
      source = file.read()
    for match in TOKEN.finditer(source):
      if match["comment"]:
        print(match["comment"])

if __name__ == "__main__":
  main()