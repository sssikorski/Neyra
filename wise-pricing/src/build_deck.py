"""Inline Lucide icons into a deck: {{name}} -> <svg>.
Usage: build_deck.py <icons_dir> [src_template] [out_html]"""
import re, sys, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
icons = pathlib.Path(sys.argv[1])
src_path = root / (sys.argv[2] if len(sys.argv) > 2 else "src/deck.template.html")
out_path = root / (sys.argv[3] if len(sys.argv) > 3 else "wise-office-deck.html")
src = src_path.read_text()
def svg(m):
    s = (icons / f"{m.group(1)}.svg").read_text()
    s = re.sub(r"<!--.*?-->", "", s, flags=re.S)
    s = re.sub(r"<svg[^>]*>", lambda t: re.sub(r'\s(width|height|class|stroke-width)="[^"]*"', "", t.group(0)), s, count=1)
    return " ".join(s.split())
out_path.write_text(re.sub(r"\{\{([a-z0-9-]+)\}\}", svg, src))
