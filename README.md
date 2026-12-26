# meshview.github.io

The website of [Meshview](https://github.com/meshview), served at
<https://meshview.github.io>.

Plain HTML and one stylesheet, `meshview.css`. GitHub Pages serves this
repository's `master` branch as it stands, and `.nojekyll` keeps Jekyll from
processing it: the pages are written by `build.py`, below, and committed. It is
made of Meshview's own pieces, its header bar, cards and colours, with the same
Inter typeface (`fonts/`, SIL Open Font License) and Tabler icons (`icons/`,
MIT) the interface carries. The flags in the footer are SVG in `flags/`, as
emoji flags do not show on Windows.

| Page | English | Template |
|---|---|---|
| The way in, to every project | `index.html` | `templates/index.html` |
| Meshview Rust, for Meshtastic | `meshview/index.html` | `templates/meshview.html` |
| Meshview Core, for MeshCore | `core/index.html` | `templates/core.html` |
| Meshview Planet, the map of many instances | `planet/index.html` | `templates/planet.html` |

The other languages are the same under their folder: `es/meshview/index.html`.

The pages are not edited by hand. Each has one template in `templates/`, the
English page with its texts marked, and each other language a catalog,
`lang/<code>.json`, from the English text to its translation. After changing any
of them:

```sh
python3 build.py
```

writes every page, with nothing but Python's standard library, and prints the
texts a catalog lacks, as JSON to fill in, and those no template asks for any
more. `--check` only tells whether the pages are up to date. A new language is a
line in `LANGUAGES`, in `build.py`, and its catalog.

The addresses without a language, `/`, `/meshview/`, `/core/` and `/planet/`, are
the English pages and everybody's way in: they take the visitor to the first
language their browser asks for that there is, or to the one they chose in the
menu, which is remembered. With `?lang=<code>`, as a program may link here, they
go to that one. An address with a language stays in it, and without JavaScript
each is just its page (`templates/language.js`).

Each project wears one of the interface's accents, with `data-accent` on
`<html>` or on its card: green for Meshview, tile for Meshview Core, and blue,
the default, for what they share and for Meshview Planet. Light or dark follows
the browser.

The header leads to the two networks only: Planet's page is reached from its card
on the way in.

The addresses `/` and `/es/`, `og-instance.png`, `og-instance-node.png`, those
two under `core/`, `/core/` itself, `shots/en-dashboard.webp` and
`shots/core-en-dashboard.webp` have to stay: released versions and the projects'
READMEs link to them.

The screenshots in `shots/` are WebP, 1600×900, light and in the language of
their page, but for Core and Planet, which are only in English and Spanish: the
Galician pages show the Spanish ones and the Portuguese the English (the last
field of `LANGUAGES`); the `nodes-technical` ones, dark and in the technical
style. Those of Meshview are from O Zulo's mesh, with the green accent; those of
Meshview Core, `core-*`, from its MeshCore instance, with tile, its default.
None shows what anybody writes in the chat. Those of Meshview Planet,
`planet-*`, have real nodes, but the addresses of the instances are made up: the
website names no public one. `og.png`, `meshview/og.png`, `core/og.png` and
`planet/og.png` are the images a link to each page shows where it is pasted,
1200×630. `og-instance.png`, the same size, is the one a link to a Meshview
instance shows when the instance has no `domain` configured to serve its own
from: the same picture Meshview carries, its mark and name with no words that
might not fit the instance. `og-instance-node.png` is its picture for a link to
a node, 600×600 to show small beside the node's details: the mark of a node,
with Meshview's in a corner. Under `core/`, the same two for Meshview Core, the
pictures it carries, in its colours.

To look at it before publishing:

```sh
python3 -m http.server 8000
```

Free software, under the GNU Affero General Public License, version 3 or later,
as Meshview is.
