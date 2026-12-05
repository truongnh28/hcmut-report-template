"""Fill {{example-name}} placeholders in README.template.<lang>.md with code from examples.py,
writing README.md (en) and README.vi.md (vi) in annotate-plus/.   Run: python3 examples/build_readme.py"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from examples import EXAMPLES  # noqa: E402

TARGET = {"en": "README.md", "vi": "README.vi.md"}
for lang, out in TARGET.items():
    with open(os.path.join(HERE, f"README.template.{lang}.md"), encoding="utf-8") as f:
        text = f.read()
    text = re.sub(r"\{\{([\w-]+)\}\}", lambda m: EXAMPLES[lang][m.group(1)].strip() if m.group(1) in EXAMPLES[lang] else m.group(0), text)
    with open(os.path.join(ROOT, out), "w", encoding="utf-8") as f:
        f.write(text)
    print(out)
