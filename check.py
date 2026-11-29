"""Site checks. Run before pushing:  python check.py   (add --doi to also confirm every DOI exists)

Checks every page for:
- links inside the site that point to a missing file or section
- duplicate ids
- citation numbers: each one matches its reference, and they appear in order 1, 2, 3...
"""
import json, pathlib, re, sys, urllib.parse, urllib.request

ROOT = pathlib.Path(__file__).parent
pages = {p.name: p.read_text(encoding="utf-8") for p in sorted(ROOT.glob("*.html"))}
problems = []

for name, html in pages.items():
    ids = re.findall(r'\sid="([^"]+)"', html)
    for dup in sorted({i for i in ids if ids.count(i) > 1}):
        problems.append(f"{name}: duplicate id '{dup}'")

    for href in re.findall(r'(?:href|src)="([^"]+)"', html):
        if re.match(r"[a-z]+:", href):  # outside link (https:, mailto:)
            continue
        file, _, anchor = href.partition("#")
        file = file or name
        if not (ROOT / file).exists():
            problems.append(f"{name}: link to missing file '{href}'")
        elif anchor and file in pages and f'id="{anchor}"' not in pages[file]:
            problems.append(f"{name}: link to missing section '{href}'")

    if 'id="references"' in html:
        body = html[:html.index('id="references"')]
        for target, label in re.findall(r'<a href="#r(\d+)">(\d+)</a>', body):
            if target != label:
                problems.append(f"{name}: citation shows {label} but links to reference {target}")
        order = list(dict.fromkeys(int(n) for n in re.findall(r'href="#r(\d+)"', body)))
        refs = [int(n) for n in re.findall(r'<li id="r(\d+)"', html)]
        if order != sorted(order) or refs != list(range(1, len(refs) + 1)) or set(order) != set(refs):
            problems.append(f"{name}: citations should first appear as 1..{len(refs)} in order, got {order}")

if "--doi" in sys.argv:
    dois = sorted({d for html in pages.values() for d in re.findall(r'https://doi\.org/([^"]+)', html)})
    for doi in dois:
        url = "https://doi.org/api/handles/" + urllib.parse.quote(doi, safe="/()")
        try:
            ok = json.load(urllib.request.urlopen(url, timeout=20)).get("responseCode") == 1
        except Exception:
            ok = False
        if not ok:
            problems.append(f"DOI does not resolve: {doi}")
    print(f"checked {len(dois)} DOIs")

print("\n".join(problems) or f"all checks passed ({len(pages)} pages)")
sys.exit(1 if problems else 0)
