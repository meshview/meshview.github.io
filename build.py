#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 Óscar García Amor <ogarcia@connectical.com>
"""Write the website's pages, one per template and language.

    python3 build.py            write them
    python3 build.py --check    only tell whether they are up to date

A template is the English page: `{{ Text }}` is replaced by its translation in
lang/<code>.json, keyed by the English one, and `${name}` by what `values`
below gives. A text without a translation, or a translation no template asks
for, is an error, and what is missing is printed as JSON to fill in.
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SITE = "https://meshview.github.io/"

# code: its own name, its folder, og:locale and the language of its screenshots of
# Core and Planet, which are only in English and Spanish.
# English comes first, without a folder: its addresses are everybody's way in,
# and choose the visitor's language (templates/language.js).
LANGUAGES = {
    "en": ("English", "", "en_GB", "en"),
    "es": ("Español", "es/", "es_ES", "es"),
    "gl": ("Galego", "gl/", "gl_ES", "es"),
    "pt": ("Português", "pt/", "pt_PT", "en"),
}

# template: the page's folder.
PAGES = {
    "index.html": "",
    "meshview.html": "meshview/",
    "core.html": "core/",
    "planet.html": "planet/",
}


def values(code, page):
    name, folder, locale, shots = LANGUAGES[code]
    root = "../" * (folder + page).count("/") or "./"
    alternates = [(c, SITE + f + page) for c, (_, f, _, _) in LANGUAGES.items()]
    alternates.append(("x-default", SITE + page))
    menu = []
    # The page's own language first, the rest by name.
    order = sorted(LANGUAGES, key=lambda other: (other != code, LANGUAGES[other][0]))
    for other in order:
        its_name, its_folder, _, _ = LANGUAGES[other]
        # The bare address goes to the visitor's language: ask it for English.
        ask = "" if its_folder else f"?lang={other}"
        current = ' aria-current="true"' if other == code else ""
        menu.append(
            f'<a href="{root}{its_folder}{page}{ask}" hreflang="{other}" '
            f'lang="{other}"{current}>{its_name}</a>'
        )
    script = (HERE / "templates/language.js").read_text().rstrip().split("\n")
    script = "\n".join(line for line in script if not line.lstrip().startswith("//"))
    script = script.replace("LANGUAGES", json.dumps({c: v[1] for c, v in LANGUAGES.items()}))
    script = script.replace("ROOT", json.dumps(root)).replace("PAGE", json.dumps(page))
    script = script.replace("CODE", json.dumps(code))
    return {
        "code": code,
        "CODE": code.upper(),
        "name": name,
        "folder": folder,
        "root": root,
        "home": root + folder,
        "shots": shots,
        "locale": locale,
        "language_script": "<script>\n" + script + "\n    </script>",
        "alternates": "\n    ".join(
            f'<link rel="alternate" hreflang="{c}" href="{url}" />' for c, url in alternates
        ),
        "other_locales": "\n    ".join(
            f'<meta property="og:locale:alternate" content="{v[2]}" />'
            for c, v in LANGUAGES.items()
            if c != code
        ),
        "languages": "\n          ".join(menu),
    }


def main():
    check = "--check" in sys.argv[1:]
    failed = False
    for code, (_, folder, _, _) in LANGUAGES.items():
        catalog = {} if code == "en" else json.loads((HERE / f"lang/{code}.json").read_text())
        used, missing = set(), {}

        def text(match):
            english = match[1]
            used.add(english)
            if code != "en" and not catalog.get(english):
                missing[english] = ""
            return catalog.get(english) or english

        pages = {}
        for template, page in PAGES.items():
            html = (HERE / "templates" / template).read_text()
            html = re.sub(r"\{\{ (.*?) \}\}", text, html)
            known = values(code, page)
            html = re.sub(r"\$\{(\w+)\}", lambda m: known[m[1]], html)
            pages[HERE / folder / page / "index.html"] = html
        stale = [english for english in catalog if english not in used]
        if missing:
            print(f"lang/{code}.json lacks:", json.dumps(missing, ensure_ascii=False, indent=2))
        if stale:
            print(f"lang/{code}.json has, and no template asks for:", *stale, sep="\n  ")
        if missing or stale:
            failed = True
            continue
        for path, html in pages.items():
            if path.exists() and path.read_text() == html:
                continue
            print(("out of date: " if check else "written: ") + str(path.relative_to(HERE)))
            if check:
                failed = True
            else:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(html)
    sys.exit(failed)


if __name__ == "__main__":
    main()
