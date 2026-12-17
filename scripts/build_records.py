"""Build the publication, patent and reviewer lists in index.html from data/records.json.

Usage: python3 scripts/build_records.py
Only the text between <!--records:NAME--> and <!--/records:NAME--> is rewritten.
"""
import html
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = lambda v: html.escape(str(v), quote=True)


def publication(p):
    t = E(p["title"])
    return (f'<article><span class="pub-year">{p["year"]}</span>'
            f'<div><h3>{t}</h3><p>{E(p["journal"])}</p></div>'
            f'<a aria-label="Open DOI for {t}" href="{E(p["link"])}" rel="noreferrer" target="_blank">DOI ↗</a></article>')


def patent(p):
    fields = "".join(f"<span><small>{E(k)}</small><strong>{E(v)}</strong></span>" for k, v in p["fields"])
    return f'<article class="patent-item"><h3>{E(p["title"])}</h3><div class="patent-meta">{fields}</div></article>'


def reviewer(r):
    t = E(r["title"])
    quartile = f'<span class="reviewer-quartile">{E(r["quartile"])}</span>' if r.get("quartile") else ""
    sc = (f'<a class="scimago-link" href="{E(r["scimago"])}" rel="noopener noreferrer" target="_blank">View quartile on SCImagoJR ↗</a>'
          if r.get("scimago") else "")
    return (f'<article class="reviewer-card" data-sort-date="{E(r["sort_date"])}" data-sort-year="{r["sort_year"]}">'
            f'<div class="reviewer-meta">{quartile}<span class="reviewer-year">{E(r["year"])}</span></div>'
            f'<h3>{t}</h3><p class="reviewer-detail">{E(r["detail"])}</p>'
            f'<a aria-label="Open certificate PDF for {t}" class="certificate-link" href="{E(r["certificate"])}" rel="noopener noreferrer" target="_blank">'
            f'<img alt="Reviewer certificate for {t}" loading="lazy" src="{E(r["thumb"])}"></a>'
            f'<div class="certificate-caption">View certificate PDF ↗</div>{sc}</article>')


BLOCKS = {
    "publications": ("publications", publication),
    "patents": ("patents", patent),
    "reviewers": ("reviewers", reviewer),
}


def main():
    data = json.load(open(os.path.join(ROOT, "data", "records.json"), encoding="utf-8"))
    path = os.path.join(ROOT, "index.html")
    s = open(path, encoding="utf-8", newline="").read()
    for key, (name, fn) in BLOCKS.items():
        body = "".join(fn(x) for x in data[key])
        pat = re.compile(r"(<!--records:%s-->)(.*?)(<!--/records:%s-->)" % (name, name), re.S)
        assert len(pat.findall(s)) == 1, name
        s = pat.sub(lambda m: m.group(1) + body + m.group(3), s, count=1)
    open(path, "w", encoding="utf-8", newline="").write(s)
    print("index.html lists rebuilt:", {k: len(data[k]) for k in BLOCKS})


if __name__ == "__main__":
    main()
