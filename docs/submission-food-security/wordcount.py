"""Word counts for the Food Security submission.

The journal counts body words excluding abstract, keywords, references,
figures and tables. This strips LaTeX markup, drops display-math environments'
contents only where they are pure numbers, and excludes table/figure blocks.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def strip_latex(text: str) -> str:
    # drop table and figure environments entirely
    text = re.sub(r"\\begin\{table\}.*?\\end\{table\}", " ", text, flags=re.S)
    text = re.sub(r"\\begin\{figure\}.*?\\end\{figure\}", " ", text, flags=re.S)
    # keep the words inside \caption-less prose; drop comments
    text = re.sub(r"(?<!\\)%.*", "", text)
    # \section etc: keep their title text
    text = re.sub(r"\\(section|subsection|subsubsection)\*?\{([^}]*)\}", r" \2 ", text)
    # \label, \ref, \cite and similar vanish
    text = re.sub(r"\\(label|ref|input|includegraphics|bibliography|bibitem)\*?(\[[^\]]*\])?(\{[^}]*\})?", " ", text)
    # inline math: keep as a token
    text = re.sub(r"\$[^$]*\$", " M ", text)
    text = re.sub(r"\\\[.*?\\\]", " M ", text, flags=re.S)
    text = re.sub(r"\\\(.*?\\\)", " M ", text, flags=re.S)
    # remaining commands
    text = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?", " ", text)
    text = text.replace("{", " ").replace("}", " ").replace("\\", " ")
    return text


def count(path: Path) -> int:
    return len(strip_latex(path.read_text(encoding="utf-8")).split())


total = 0
for name in ["introduction", "methods", "results", "discussion"]:
    n = count(ROOT / f"{name}.tex")
    total += n
    print(f"{name:12s} {n:6d}")
print(f"{'BODY TOTAL':12s} {total:6d}")
print(f"{'declarations':12s} {count(ROOT / 'declarations.tex'):6d}")

abstract = (ROOT / "main.tex").read_text(encoding="utf-8")
m = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", abstract, flags=re.S)
print(f"{'abstract':12s} {len(strip_latex(m.group(1)).split()):6d}")
sys.exit(0 if total <= 8000 else 1)
