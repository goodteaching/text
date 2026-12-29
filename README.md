# text

The Good Teaching texts, in plain files that can be read, searched and corrected. This repository is public, and it replaces the text folders of [goodteaching/ministry](https://github.com/goodteaching/ministry). `ministry` is no longer updated: a Rool machine that still refreshes from it has to be moved to this one. [HISTORY.md](HISTORY.md) says what was moved here, what was left out and why. The history of every file goes back to where it began, in July 2011 for the oldest.

| Folder | What belongs there | Edited by hand? |
|---|---|---|
| `ministry/` | The ministry volumes, one `.txt` per volume, with the author and title lists | Yes |
| `ministry-json/` | The same volumes, one `.json` each, with speakers, articles, Scriptures and footnotes worked out | No, made by a script |
| `hymns/` | 456 hymns in English, German, Italian and Dutch: one `.txt` per hymn per language, and `.csv` lists. `hymns.json` is made from them by a script | Yes, except `hymns.json` |
| `bible/` | KJV and Darby text, and the Darby footnotes | No |
| `magazines/` | One `.json` per issue | No, made by scripts |
| `initials/` | Speakers' initials, one `.json` per servant | No, made by scripts |
| `index/` | Indexes of the ministry and hymns | No, made by scripts |
| `corrections/` | Lists of suspected misprints, one spreadsheet per volume. Nothing in a list is changed in the text until it is agreed | Yes |
| `rool/` | Instructions and the small scripts that a Rool machine runs | Yes |

**Correcting something:** edit the `.txt` file (or, for the hymn details, the `.csv` lists). The `.json` files are made from those, so a change made in the `.json` would be lost the next time it is rebuilt.

**Not here:** build scripts, website code, database dumps, passwords, or recordings and scans of tunes.

## Installing on a Rool machine

Paste this into a machine that has none of these files:

> Build the Good Teaching library from
> `https://raw.githubusercontent.com/goodteaching/text/main/rool/GoodTeaching.md`

Afterwards, **"Refresh from repo"** downloads only what is new or changed. [rool/GoodTeaching.md](rool/GoodTeaching.md) has the details, the checks and the totals to expect.

## Licences

The King James Version and the Darby translation are public domain, as are the English hymn texts of the eighteenth and nineteenth centuries. The German, Italian and Dutch hymn translations and the ministry texts were transcribed by goodteaching.org; treat their status as needing a check before commercial reuse.
