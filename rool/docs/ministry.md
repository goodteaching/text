# Ministry volumes

389 volumes, holding 13,659 articles by the Brethren teachers, one `.json` file
for each volume, with a tool that searches, opens and cites them.

## Files

| File | Contents |
|---|---|
| `ministry/<writer>/<writer><n>.json` | a volume; 15 writer folders |
| `ministry/ministry.py` | the lookup tool |
| `ministry/index.json` | article index: 389 volumes, 13,659 articles |
| `ministry/Index.md` | the volumes, readable, grouped by writer |
| `ministry/authors.json` | writer folder → name: `{"smc": {"name": "S. McCallum", "fullname": "Stanley McCallum"}, ...}` |
| `ministry/README.md` | the full layout of a volume |

Folders: `ajg cac chm fer grc gvw jbs jdg jgb jnd jr jt smc wj wjh`. `jt` is James
Taylor, Senior.

The volumes are made by a script from typed `.txt` files, which are in the
`ministry/` folder of the repository and not on the machine. A correction is made
in the `.txt` there, never in the `.json`.

## Commands

```bash
M=ministry/ministry.py

python3 $M --search heavenly calling            # paragraphs with every word
python3 $M --search heavenly calling --exact    # the words together
python3 $M --search priesthood --in jt18        # one volume; --in jt for one writer
python3 $M --search priesthood --speaker CAC    # only what these initials say
python3 $M --titles "supper"                    # articles by title
python3 $M --read "Hebrews 9"                   # articles where this Scripture was read
python3 $M --volume jt18                        # the articles in a volume, numbered
python3 $M --article jt18 3                     # a whole article
python3 $M --page jt18 248                      # a page
python3 $M --who jt18 WHB                       # who the initials stand for
```

Results stop at 20 and say how many there are; `--limit 0` prints them all. Every
result gives the article title, file, volume and page, ready to cite, and the
speaker where there is one. `--json` gives the data itself. A search of the whole
library takes some seconds; `--in` is quicker. `--read` finds the chapter or verse
as it is written, so a chapter inside a range (`Romans 6 - Romans 8`) is not found
by its own number.

```bash
# every hymn reference in the ministry
python3 hymns/hymns.py --scan ministry/*/*.json
```

## A volume

`ministry/README.md` has every field. The essentials:

- **Volume**: `author`, `volume`, `title`, `articles`. In some `jt/` volumes `parts`
  tells which earlier volume, place and year a run of pages came from.
- **Article**: `number`, `title`, `group`, `pages`, `scriptures` (read at the
  beginning), `place`, `date`, `speakers`, `paragraphs`. A field that is not known is
  left out. `title` is `null` for matter printed before the first article.
- **Paragraph**: `page`, `text`, `speaker`, `refs` (Scriptures it refers to), `notes`
  (its footnotes). `same_speaker` means that no initials are printed there and the
  brother before is still speaking. `joins` means that it runs on from the
  paragraph before, over a page.
- **Marks in the text**: `*italics*`, `@` before a Scripture, `` ` `` before a hymn
  reference (see `hymns.md`), `{23}` where page 23 begins, `[^1]` for footnote 1.
  Apart from italics, leave them out of a quotation.

## Speakers

Each reading lists its own `speakers`, so nothing has to be looked up:

| In `speakers` | Meaning |
|---|---|
| `name`, `place` | who the initials stand for in this article |
| `uncertain` | the initials index marks the name or place with a query |
| `either` | two or more brothers in the volume have these initials: give them all |
| initials alone | the index has no name: give the initials as printed |

The names come from the JT initials index (`initials.md`), so they are known for
`jt/` volumes 1–100 only. An article without `speakers` is an address: the speaker
is the writer whose folder the file sits in. **Never guess a name.**

## Particular folders

`gvw/` is G. V. Wigram: `gvw1`–`gvw3` *Memorials of the Ministry of G. V.
Wigram* (vol. 3 is his letters, one article per letter), `gvw4`–`gvw6`
*Gleanings* (first to third series), `gvw7` *Short Papers*, `gvw8` extracts
from *Collectanea* and other papers. The source has no printed page numbers, so
the "page" in `gvw` is the article's number within the volume. Cite `gvw` by volume
and article title, not by page number.

`jdg/` is J. D. Gray (James Duncan Gray): `jdg1`–`jdg2` *Ministry by Jim D
Gray*, Volumes 1 and 2 (ed. Andrew Burr, 2023), converted from the Word
editions. The pages follow Word's pagination with the first article on page 1, as
printed in Volume 2; the editor's introduction is on page 0. Pages holding only a
"Key to initials" list are omitted, so a few numbers are skipped (vol. 1 p. 86;
vol. 2 pp. 127, 212).

`jnd/` is J. N. Darby. A `�` is a letter lost before 2011, mostly in French
and German words (430 of them). The Greek was turned into Greek letters by a script
and has not been checked by a reader of Greek. In `jnd43`–`jnd47` the text says
"(see footnote)" about 1,100 times, but the footnotes are missing. Say so where it
matters; never supply what is lost.

## `index.json`

One entry per volume, keyed by path. The refresh makes it from the volumes.

```json
"ajg/ajg1.json": {
  "volume_title": "Piety and other addresses",
  "author": "A. J. Gardiner",
  "pages": 406,
  "articles": [
    {"number": 1, "title": "PIETY", "file": "ajg/ajg1.json", "line": 13, "group": "", "page": 1,
     "scripture": "@1 Timothy 2:1-4; @1 Timothy 3:14-16", "place": "", "date": "", "reading": false}
  ]
}
```

`number` is the one to give to `--article`. `line` is where the article begins in
the file. `scripture` can be passed to `expand.py` as it stands. `reading` is true
when several brothers speak.

## Counts to check against

| Measure | Expected |
|---|---|
| volumes | 389 |
| writer folders | 15 |
| articles in `index.json` | 13,659 |
| articles that are readings | 2,944 |
| articles with Scriptures read | 7,511 (7,508 resolving, measured with `expand.py` on 29 Dec 2026) |
| hymn references | 541 (534 resolving) |

## Notes on use

- Cite **article title, file and page number**. Quote page numbers **without
  braces** — "page 23" or "p. 23", never `{23}`.
- The texts were typed from printed volumes, and the typos are in the source.
  When a reference or a word looks wrong, check the context before correcting
  it, and say when you have corrected something.
- Refer to the speakers as brothers, and always name a brother as "Mr Surname"
  — Mr Taylor, Mr Coates, Mr Gardiner — never the surname alone, in prose,
  citations and summaries alike.
