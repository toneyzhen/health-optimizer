"""Site checks. Run before pushing:  python check.py   (add --doi to also confirm every DOI and outside link works)

Checks every page for:
- links inside the site that point to a missing file or section
- duplicate ids
- citation numbers: each one matches its reference, and they appear in order 1, 2, 3...
- "Last reviewed" dates: a warning (not a failure) once a page is more than 12 months old
- asset versions: pages load style.css?v=<hash> so a deploy never pairs new HTML with a cached old stylesheet.
  After editing style.css, nav.js, anchors.js or icons.svg, run  python check.py --stamp  to update them.
"""
import datetime, hashlib, json, pathlib, re, sys, urllib.error, urllib.parse, urllib.request

ROOT = pathlib.Path(__file__).parent
MONTHS = ["January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December"]
problems = []

ASSETS = ("style.css", "nav.js", "anchors.js", "icons.svg")
# Hash with LF line endings so Windows and Linux checkouts agree.
versions = {a: hashlib.sha256((ROOT / a).read_bytes().replace(b"\r\n", b"\n")).hexdigest()[:10] for a in ASSETS}
for page in sorted(ROOT.glob("*.html")):
    raw = page.read_bytes().decode("utf-8")  # bytes keep each file's line endings when stamping
    stamped = re.sub(rf'((?:href|src)="({"|".join(map(re.escape, ASSETS))}))(?:\?v=\w+)?(?=[#"])',
                     lambda m: f"{m[1]}?v={versions[m[2]]}", raw)
    if stamped == raw:
        continue
    if "--stamp" in sys.argv:
        page.write_bytes(stamped.encode("utf-8"))
        print(f"stamped {page.name}")
    else:
        problems.append(f"{page.name}: asset versions are out of date; run  python check.py --stamp")

pages = {p.name: p.read_text(encoding="utf-8") for p in sorted(ROOT.glob("*.html"))}

for name, html in pages.items():
    ids = re.findall(r'\sid="([^"]+)"', html)
    for dup in sorted({i for i in ids if ids.count(i) > 1}):
        problems.append(f"{name}: duplicate id '{dup}'")

    for href in re.findall(r'(?:href|src)="([^"]+)"', html):
        if re.match(r"[a-z]+:", href):  # outside link (https:, mailto:)
            continue
        file, _, anchor = href.partition("#")
        file = file.split("?")[0] or name
        if not (ROOT / file).exists():
            problems.append(f"{name}: link to missing file '{href}'")
        elif anchor and f'id="{anchor}"' not in (pages.get(file) or (ROOT / file).read_text(encoding="utf-8")):  # pages and icons.svg
            problems.append(f"{name}: link to missing section '{href}'")

    reviewed = re.search(r"Last reviewed (\w+) (\d{4})", html)
    if reviewed and reviewed.group(1) in MONTHS:
        today = datetime.date.today()
        age = (today.year - int(reviewed.group(2))) * 12 + today.month - MONTHS.index(reviewed.group(1)) - 1
        if age > 12:
            print(f"warning: {name} was last reviewed {age} months ago; recheck its sources and update the date")
    elif reviewed:
        problems.append(f"{name}: can't read the 'Last reviewed' month '{reviewed.group(1)}'")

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
        ok = False
        for _ in range(2):  # doi.org times out now and then; one retry stops false alarms
            try:
                ok = json.load(urllib.request.urlopen(url, timeout=20)).get("responseCode") == 1
                break
            except Exception:
                pass
        if not ok:
            problems.append(f"DOI does not resolve: {doi}")
    print(f"checked {len(dois)} DOIs")

    # Tool buttons and web-page references: only 404/410 fail. Some sites block or stall scripts (CDC), so those are warnings.
    links = sorted({u for html in pages.values() for u in re.findall(r'<a [^>]*href="(https://[^"]+)"', html)
                    if not u.startswith("https://doi.org/")})
    for url in links:
        try:
            urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=20).close()
        except urllib.error.HTTPError as e:
            if e.code in (404, 410):
                problems.append(f"outside link is gone ({e.code}): {url}")
            else:
                print(f"could not confirm ({e.code}), check by hand: {url}")
        except Exception as e:
            print(f"could not confirm ({type(e).__name__}), check by hand: {url}")
    print(f"checked {len(links)} outside links")

print("\n".join(problems) or f"all checks passed ({len(pages)} pages)")
sys.exit(1 if problems else 0)
