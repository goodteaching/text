# Instructions

This folder is the operating manual for the library. Each document describes one
source in full: what the files are, how they are structured, the syntax used to
refer to things inside them, the commands that read them, and the totals to check
against.

**Start with `GoodTeaching.md`.** It is the build instruction: one prompt to
build the library on a fresh machine, one command to refresh it from the
repository, the checks to run and the counts to expect.

| Document | Source | Files |
|---|---|---|
| `GoodTeaching.md` | The build and refresh: install, layout, checks, counts, rules, known quirks | all of the below |
| `docs/bible.md` | KJV and Darby verse text, and the citation expander | `bible/KJV.json`, `Darby.json`, `expand.py` |
| `docs/hymns.md` | 456 hymns in four languages, and hymn citation lookup | `hymns/hymns.json`, `hymns.py` |
| `docs/ministry.md` | 389 volumes, 13,659 articles, their index, and the tool that reads them | `ministry/`, `ministry.py` |
| `docs/initials.md` | Who the speakers' initials stand for | `initials/` |
| `docs/magazines.md` | The magazine source — the repository owner's own document | `magazines/` |

Paths in these documents are as they are on an installed machine, relative to
`/rool-drive`. The repository has the same folders, except for these:

| In the repository | On an installed machine |
|---|---|
| `ministry-json/` | `ministry/`; `index.json` and `Index.md` are made there by the refresh |
| `ministry/authors.json` | `ministry/authors.json` |
| `index/hymns.md` | `hymns/Hymns Index.md` |
| `rool/tools/expand.py`, `rool/tools/hymns.py`, `rool/tools/ministry.py` | `bible/expand.py`, `hymns/hymns.py`, `ministry/ministry.py` |
| `rool/tools/refresh.py` | `Good Teaching/refresh.py` |
| `rool/GoodTeaching.md`, `rool/README.md`, `rool/docs/` | `Good Teaching/Docs/` |
| `rool/prompts/` | `Good Teaching/Prompts/` |

`magazines.md` is written and maintained by the repository owner; it is the model
the other documents follow.

`tools/` holds the three lookup tools and the installer: `expand.py`,
`hymns.py`, `ministry.py` and `refresh.py`.

`prompts/` holds the same knowledge in a different shape: self-contained prompts
that build a working library on a machine that has none of these files. They are
for handing to people, not for reference.

## House rules

- **The text is the authority.** Tools resolve references; they do not correct
  them. Where a citation is a misprint in the source, say so and leave it.
- **Never guess a reference.** If a tool returns nothing, report the article
  file and page, and quote what the text actually says.
- **Cite the place.** Article title, file, page number. A quotation from these
  volumes without its page is not much use to a preacher or a student. Quote the
  page without braces — "page 23" or "p. 23", never `{23}`. In `gvw` the page
  numbers are article numbers, not printed pages: cite the volume and article
  title instead.
- **Name the brothers with honour.** In the ministry volumes, always
  "Mr Surname" — Mr Taylor, Mr Coates, Mr Gardiner — never the surname alone,
  in prose, citations and summaries alike.
- **Titles follow the medium.** In the magazines a servant is first name and
  surname as the magazine gives him — Alan Munro, Richard Brown — without an
  honorific. The rule follows the source, not the person.
- **Keep the totals honest.** Every document here states expected counts
  (13,659 articles; 7,508 of 7,511 `scriptures` resolving; 534 of 541
  hymn references resolving). If a rebuild gives different numbers, something
  has changed and it should be investigated, not absorbed.
