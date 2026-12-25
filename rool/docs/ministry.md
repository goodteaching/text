# Ministry Texts

389 text files, one per volume, holding 13,659 articles by the Brethren teachers,
with indexes that make them searchable.

## Files

| File | Contents |
|---|---|
| `ministry/<initials>/<initials><n>.txt` | the text, 15 writer folders |
| `ministry/index.json` | article index: 389 volumes, 13,659 articles (2.1 MB) |
| `ministry/Index.md` | the same, readable, grouped by writer |
| `ministry/authors.json` | writer folder → name: `{"smc": {"name": "S. McCallum", "fullname": "Stanley McCallum"}, ...}` |
| `ministry/volume_titles.json` | fallback titles, from the goodteaching database, for volumes with no `{#...}` line |
| `initials/jt.json` | the JT initials index: 8,969 entries, volumes 1–100 (see `initials.md`) |

Folders: `ajg cac chm fer grc gvw jbs jdg jgb jnd jr jt smc wj wjh`.

**Writers.** Look a writer up in `authors.json` by folder name: it gives the
short name used in `Index.md` and `index.json` and the full name. `jt` is
James Taylor, Senior.

`initials/jt.json` is the initials index for the JT volumes and applies only
to `jt/` — for any other folder, the speaker is the writer whose folder the
file sits in.

`gvw/` is G. V. Wigram: `gvw1`–`gvw3` *Memorials of the Ministry of G. V.
Wigram* (vol. 3 is his letters, one article per letter), `gvw4`–`gvw6`
*Gleanings* (first to third series), `gvw7` *Short Papers*, `gvw8` extracts
from *Collectanea* and other papers. The source has no printed page numbers, so
in `gvw` each article has its own `{N}`: the "page" is the article's number
within the volume, not a printed page. Cite `gvw` by volume and article title,
not by page number.

`jdg/` is J. D. Gray (James Duncan Gray): `jdg1`–`jdg2` *Ministry by Jim D
Gray*, Volumes 1 and 2 (ed. Andrew Burr, 2023), converted from the Word
editions. `{N}` follows Word's pagination with the first article on page 1, as
printed in Volume 2; the editor's introduction is the `PREFATORY NOTE` at `{0}`.
Pages holding only a "Key to initials" list are omitted, so a few numbers are
skipped (vol. 1 p. 86; vol. 2 pp. 127, 212).

## Text format

The full specification is `ministry/README.md`; the essentials:

- `{1}` `{2}` — page numbers, on the line *before* the page's first line
- `{#Volume 1 - An Outline of Genesis}` — volume title
- `$ARTICLE GROUP NAME`, then `| City | Date`, then a summary line
- **Title**: a line more than 70% uppercase (A–Z against a–z and full stops), with no `<` or `>`
  once any `<sup>...</sup>` is removed. A line starting `%` is a sub-title, not a title
- **Scriptures**: the line immediately after a title, `@`-prefixed, `;`-separated
- `*italics*`; `~` is a possessive apostrophe
- `` ` `` introduces a hymn reference (see `hymns.md`)
- `¦` or `<sup>` introduces a footnote
- `{` `}` and page numbers are structural, never part of the prose

A paragraph ending mid-sentence continues over the page break.

## `index.json`

One entry per file, keyed by path:

```json
"ajg/ajg1.txt": {
  "volume_title": "Piety and other addresses",
  "author": "A. J. Gardiner",
  "pages": 406,
  "article_groups": [{"name": ..., "where": "| City | Date", "file": ..., "line": ...}],
  "articles": [
    {"title": "PIETY", "file": "ajg/ajg1.txt", "group": "",
     "line": 3, "scripture": "@1 Timothy 2:1-4; @1 Timothy 3:14-16"}
  ]
}
```

`line` is 1-based and points at the title line, so `sed -n '3p'` is the title
and `4,` is the article. Use it to jump straight to the text rather than
grepping titles, which recur across volumes.

`scripture` is the `@` line straight after the title, or `""` if there is none.
`group` is set when the title begins with the group's name, as on the site.
`pages` is the highest page number in the file. `volume_title_source:
"database"` marks a title taken from `volume_titles.json`.

`index.json` and `Index.md` are generated, and are never edited by hand. They
have to be rebuilt in the repository after any text file, or `authors.json`,
changes. The build applies the same rules as the goodteaching.org parser.

## Speakers' initials

See `initials.md`: `initials/jt.json` names the speakers in the `jt/` volumes.

## Counts to check against

| Measure | Expected |
|---|---|
| text files | 389 (one per volume) |
| writer folders | 15 |
| volumes in `index.json` | 389 |
| articles | 13,659 |
| `@` citation lines | 9,236 (9,196 resolving, 201,254 KJV verses, measured with `expand.py` on 25 Dec 2026) |
| hymn references | 541 (534 resolving) |
| JT initials entries | 8,969 |
| JT initials (distinct) | 1,547 |
| JT initials volumes | 100 |

## Commands

```bash
# every article by one writer, with page numbers
jq -r '.[] | .articles[] | "\(.file):\(.line)\t\(.title)"' ministry/index.json \
  | grep '^jt/'

# find articles whose Scriptures read include a book
jq -r '.[] | .articles[] | select(.scripture | test("Ephesians")) | "\(.title) — \(.file)"' \
  ministry/index.json

# jump to one article
sed -n '3,40p' ministry/ajg/ajg1.txt

# every hymn reference in the corpus
python3 hymns/hymns.py --scan ministry/*/*.txt
```

## Notes on use

- Cite **file, article title and page number**. The page is what a reader can
  find in print; the line number is what a machine can find in the file.
- Quote page numbers **without braces** — "page 23" or "p. 23", never `{23}`.
  The braces are file markup, not part of the citation.
- In `gvw` the `{N}` markers are article numbers, not printed pages. Cite the
  volume and the article title, not a page number.
- The texts were typed from printed volumes, and the typos are in the source.
  When a reference or a word looks wrong, check the context before correcting
  it, and say when you have corrected something.
- Refer to the speakers as brothers, and always name a brother as "Mr Surname"
  — Mr Taylor, Mr Coates, Mr Gardiner — never the surname alone, in prose,
  citations and summaries alike.
