# text

The Good Teaching texts, in plain files that can be read, searched and corrected. This repository is public, and it replaces the text folders of [goodteaching/ministry](https://github.com/goodteaching/ministry). It is being filled in stages, so until that is finished `ministry` is still the one to use.

| Folder | What belongs there | Edited by hand? |
|---|---|---|
| `ministry/` | The ministry volumes, one `.txt` per volume, with the author and title lists | Yes |
| `hymns/` | One `.txt` per hymn per language, with `.csv` lists of the hymns and tunes | Yes, except `hymns.json` |
| `bible/` | KJV and Darby text, and the Darby footnotes | Footnotes only |
| `magazines/` | One `.json` per issue | No, made by scripts |
| `initials/` | Speakers' initials, one `.json` per servant | No, made by scripts |
| `index/` | Indexes of the ministry and hymns | No, made by scripts |
| `rool/` | Instructions and the small scripts that a Rool machine runs | Yes |

**Correcting something:** edit the `.txt` or `.csv` file. The `.json` files are made from those, so a change made in the `.json` would be lost the next time it is rebuilt.

**Not here:** build scripts, website code, database dumps, passwords, or recordings and scans of tunes.
