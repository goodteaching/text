# Hymns

The 456 hymns of the 1962 hymn book in English, German, Italian and Dutch, as plain text files.

| File | What it is | Edited by hand? |
|---|---|---|
| `en/` `de/` `it/` `nl/` | One file per hymn, `001.txt` to `456.txt`. The same number is the same hymn in every language | Yes |
| `hymns.csv` | One row per hymn: first line, author, metre in each language, categories | Yes |
| `authors.csv` `meters.csv` `categories.csv` `schemes.csv` | The lists that `hymns.csv` draws on | Yes |
| `hymns.json` | Everything above in one file, for Rool and for search | No, made by a script |

`hymns.json` and [`index/hymns.md`](../index/hymns.md) are made by `hymns/build_hymns.py` in the private `tools` repository. A change made in them by hand is lost at the next build.

## A hymn file

```
# 1
# meter: C.M.

Of all the Gifts Thy love bestows,
second line of verse 1
...

first line of verse 2
...
```

- The first line is `#` and the hymn number.
- `# meter:` is the metre as that language's book prints it. `# note:` holds an instruction to the singers (German 310). `# translator:` may be added where it is known.
- A blank line starts a new verse. Verses have no numbers in the file: the first is verse 1, and so on.
- Save as UTF-8.

## The lists

They open in Excel. Save them as **CSV UTF-8**, or the accents are lost.

- `hymns.csv`: `author` must match a `name` in `authors.csv`, and each `meter_xx` a `name` in `meters.csv`. `categories` holds codes from `categories.csv`, with a space between them.
- The `id` columns are the website database's own numbers. The tune list uses the metre ids, so keep them.
- Where the metre in `hymns.csv` and the `# meter:` line differ, it is only in wording: `11.10.11.10. Dactylic` is `11.10.11.10. Dattilico.` in the Italian book.

## Adding a language

1. Make a folder named with the two-letter code, such as `fr/`, and add the files. They can be added a few at a time.
2. Add a `meter_fr` column to `hymns.csv`, and fill it in for the hymns that are there.
3. Before the build, add the language to `LANGS` and `LANG_NAMES` in `rool/tools/hymns.py`, so that Rool can read it.
4. Run the build. It finds the language from the folder name.

## `hymns.json`

A header, then a list of tables, each `{"type": "table", "name": ..., "data": [rows]}`. The layout is that of the old database export, so older readers still work. Find tables by name, not by position. Every value is a string or `null`.

| Table | Rows | Fields |
|---|---:|---|
| `hymn`, `hymn_de`, `hymn_it`, `hymn_nl` | 456 each | `hymn_no`, `meter` (as printed), `meter_id`, `author_id` |
| `hymn_line`, `hymn_line_de`, `hymn_line_it`, `hymn_line_nl` | 8,613 / 8,712 / 8,684 / 8,630 | `hymn_no`, `vers_no`, `line_no`, `line_text` |
| `authors` | 213 | `id`, `fullname`, `surname`, `firstnames`, `author_life`, `bio_url` |
| `hymn_meter` | 178 | `id`, `meter`, `rhythm`, `chorus`, `disp_order` |
| `hymn_categories` | 544 | `hymn_no`, `category_id` |
| `hymn_scheme_categories` | 14 | `id`, `code`, `name`, `scheme_id`, `disp_order` |
| `hymn_schemes` | 2 | `id`, `code`, `name` |

English tables have no ending; the others end in the language code. Verses and lines are numbered from 1. Translations sometimes join or divide verses, so verse 3 in one language is not always verse 3 in another.

## Where the text came from

It was exported on 25 December 2026 from the goodteaching.org database. The database copy of 5 November 2026, the earlier `hymns.json` and a sample of 16 pages on the live site all agreed. The wording is the database's, apart from the points below.

- **Verse numbers** start at 1 everywhere. Nine German and seven Dutch hymns of one verse had other numbers.
- **Verses that had run together** are separate again: German 59 and 87; Italian 43, 70, 85, 95, 113, 116 and 161; Dutch 54, 55, 56, 159 and 208. In Italian 94, the last line of verse 3 had slipped into verse 4. The Italian ones were checked against scans of the printed book.
- **German 310**: the instruction about the melody is a `# note:`, no longer a verse 0.
- **Dutch 169** had no metre or author. It has the author and metre of the English hymn.
- **Italian 285**: a Cyrillic letter in `GLORÏOSO` is replaced.
- **Double spaces** are single, in 13 hymns. Stray spaces are gone from five metres and one author's dates.
- Two metres that nothing used (ids 102 and 121, doubles of 53 and 36) are left out.

Misprints that were already in the database are still there, such as `bene?n` for `beneên` in the Dutch. The build lists many of them as warnings.
