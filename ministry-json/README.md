# Ministry volumes as JSON

One `.json` for each volume in `ministry/`: `ministry/jt/jt18.txt` becomes `ministry-json/jt/jt18.json`. **Made by a script: do not edit these by hand.** Correct the `.txt`, then run `ministry-json/build_json.py` from the private `goodteaching/tools` repository, which rewrites the volumes that changed.

The Rool library reads these files, as `ministry/` on the machine. A correction in a `.txt` reaches Rool only when its `.json` has been rebuilt and merged too.

In these files the reading is already done: who is speaking, where an article begins, which paragraph runs over a page, what Scripture is referred to, and which footnote belongs where. Each paragraph is on a line of its own.

## A volume

`schema` (1), `source` (the `.txt`), `writer` (folder), `author`, `author_full`, `volume`, `title`, `last_page`, `article_count`, then:

* `parts`: for J. Taylor volumes made up of earlier ones: `pages`, and where the text gives them `title`, `first_published_as`, `place`, `date`, `about`.
* `articles`

## An article

| Field | |
|---|---|
| `number`, `title` | `title` is `null` for matter printed before the first title |
| `group`, `group_note` | The series or meetings that the article belongs to |
| `pages` | First and last page |
| `scriptures` | Scriptures read at the beginning |
| `place`, `date` | Only where the text file gives them |
| `speakers` | For a reading: each speaker's `initials`, with `name` and `place` from `initials/`. `uncertain` means that the index has a query. `either` lists the people when two or more fit. Initials alone mean that the index doesn't say. Nothing is guessed |
| `notes` | Footnotes to the title |
| `paragraphs` | |

## A paragraph

| Field | |
|---|---|
| `page`, `para` | Page, and number on the page. These are MseBuilder's own numbers |
| `text` | |
| `speaker` | Initials, or `Ques` or `Rem`. Left out in addresses |
| `same_speaker` | No initials are printed here: the speaker before is still speaking |
| `joins` | Runs on from the paragraph before, over a page |
| `heading`, `quote` | A sub-heading; verse or a quotation set in |
| `refs` | Scriptures referred to, such as `Luke 3:21-23` |
| `notes` | Footnotes by number, each with `page`, `para`, `text`, `refs` |
| `loose_note` | A footnote whose mark is not in the text; the value is the mark printed |

Marks inside `text`: `*italics*`, `@` before a Scripture reference, `` ` `` before a hymn number, `{57}` where page 57 begins, `[^1]` for footnote 1. A new line inside a paragraph is `\n`, a list item begins with `•`, and the columns of a table are parted by ` | `.

## Known gaps

These are faults in the `.txt` files, not made or mended here:

* `�` marks a letter lost in the J. N. Darby volumes before 2011, mostly in French and German words (430, in 30 volumes).
* Greek in those volumes was typed in the keys of a font and is turned into Greek letters. Most of it is sure; where a key was lost, the likeliest word is given, and words that don't fit are left as typed. It has not been read through by someone who knows Greek.
* `(*see footnote*)` in J. N. Darby volumes 43 to 47 and a few others: the notes themselves are not in the `.txt`.
