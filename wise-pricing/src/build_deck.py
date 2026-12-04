"""Inline Lucide icons into the deck: {{name}} -> <svg>."""
import re, sys, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
icons = pathlib.Path(sys.argv[1])
src = (root / "src/deck.template.html").read_text()
def svg(m):
    s = (icons / f"{m.group(1)}.svg").read_text()
    s = re.sub(r"<!--.*?-->", "", s, flags=re.S)
    s = re.sub(r"<svg[^>]*>", lambda t: re.sub(r'\s(width|height|class|stroke-width)="[^"]*"', "", t.group(0)), s, count=1)
    return " ".join(s.split())
(root / "wise-office-deck.html").write_text(re.sub(r"\{\{([a-z0-9-]+)\}\}", svg, src))
