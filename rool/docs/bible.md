# Scripture Text

Verse-by-verse text of the King James Version and the Darby translation, and a
tool that turns the library's citation style into verses.

## Files

| File | Contents |
|---|---|
| `bible/KJV.json` | KJV, 66 books, 1,189 chapters, 31,102 verses |
| `bible/Darby.json` | J. N. Darby, *The Holy Scriptures* (1889), same structure, 31,102 verses |
| `bible/expand.py` | citation expander, stdlib only |

Both were taken from the `scrollmapper/bible_databases` project (public domain)
and keep its shape:

```json
{
  "translation": "KJV: King James Version",
  "source": "https://raw.githubusercontent.com/.../KJV.json",
  "books": {
    "Genesis": { "1": { "1": "In the beginning God created...", "2": "..." } }
  }
}
```

`books` → chapter number as a string → verse number as a string → verse text.

## Citation syntax in the library

Ministry articles carry the Scriptures read at the beginning. In
`ministry/index.json` they are the `scripture` of each article, each reference
prefixed with `@` and separated by semicolons:

```
@1 Timothy 2:1-4; @1 Timothy 3:14-16; @1 Timothy 4: 4-10; @1 Timothy 6:11
```

`expand.py` accepts that exactly as written, plus:

- a chapter on its own — `@Psalm 23` means the whole chapter
- verse lists with commas — `@Jude 3,4`
- ranges `3 - 5`, `3-5`, `3: 1 to 5`, `11 and 12`
- cross-chapter ranges — `@1 Peter 1: 13 - 2: 10`
- single-chapter books, where `@Jude 3` is verse 3 and not chapter 3
- full names, numbered books, common abbreviations, `Ps`/`Psalm(s)`,
  `Song of Songs`/`Canticles`, `Revelation (of St John)`
- the corpus's own slips: `as` for `;`, `l` for `1` (`3:7-l1`), `26. 26` for
  `26: 26`, footnote markers

An unresolvable reference prints nothing rather than a guess.

## Commands

```bash
# one reference
python3 bible/expand.py "@1 Peter 1: 13 - 2: 10" --trans Darby

# structured output, for scripting
python3 bible/expand.py --json "@Jude 3,4"

# point at a different Bible folder
python3 bible/expand.py --dir bible "@Psalm 23"
```

The script finds `bible/` by itself, wherever it is run from.

## What to expect

In the 389 ministry volumes 7,511 articles have a `scripture`. Of these **7,508
resolve**. The three that do not are two misprints (`@2 Corinthians 2:20-22`, a
chapter with seventeen verses, in `fer15`, and `@1 John 2:28-3` in `gvw1`) and one
that is prose, in `jnd30`. Report them with their article file; never silently
drop them.

## Notes on use

- The KJV is the translation the earlier writers quoted; the Darby is closer to
  the wording in the later ministry. When quoting a verse *as it appears in an
  article*, quote the article, not the Bible file, and say which translation
  the article is using if it is clear.
- Verse numbers differ between translations in a few places (3 John, Revelation
  in some editions). The two files here agree in verse count, so a citation that
  resolves in one resolves in the other.
