# Good Teaching — build and refresh

This is the only file needed to build the Good Teaching library on a fresh
machine, and the only file needed to keep it current afterwards. It fetches the
texts from the repository, installs the lookup tools, checks the result against
known totals, and records what it installed so that the next run downloads only
what has actually changed.

One prompt builds it:

> **Build the Good Teaching library from**
> `https://raw.githubusercontent.com/goodteaching/text/main/rool/GoodTeaching.md`

And one command keeps it current:

> **Refresh from repo**

(The file in GitHub's web view is at
`https://github.com/goodteaching/text/blob/main/rool/GoodTeaching.md`.
Use the `raw.githubusercontent.com` address above when a machine is fetching it;
the `github.com` address is the one to read in a browser.)

---

## 1. What gets built

Five data sets. Four come from the folders of the same names in the repository;
`ministry/` comes from `ministry-json/`, which a script makes from the `.txt` files.

| Folder | Contents | Files | Size |
|---|---|---|---|
| `ministry/` | 389 volumes of ministry, 13,659 articles, with `ministry.py`, `index.json`, `authors.json` | 389 `.json` + index | ~230 MB |
| `magazines/` | every issue of *A Word in its Season* and *Notes of Ministry*, one new issue of each a month (1,297 in December 2026; a refresh prints the current count) | one `.json` per issue | ~75 MB |
| `bible/` | KJV and Darby verse text, with `expand.py` | 2 JSON + 2 folders | ~22 MB |
| `hymns/` | 456 hymns in EN/DE/IT/NL, index, `hymns.py` | 2 files + 1 index | ~3 MB |
| `initials/` | who the speakers' initials stand for, one file per servant (`jt.json` so far) | 1 JSON | ~2 MB |

On the machine these live at `/rool-drive/ministry`, `/rool-drive/magazines`,
`/rool-drive/bible`, `/rool-drive/hymns`, `/rool-drive/initials`. The scripts find
their data by folder name. The installer keeps its own state in
`/rool-drive/Good Teaching/`.

## 2. Build

Two commands.

```bash
curl -fsSL https://raw.githubusercontent.com/goodteaching/text/main/rool/tools/refresh.py -o /tmp/refresh.py
python3 /tmp/refresh.py
```

The first run downloads the whole data set, about 320 MB, in roughly half a
minute on a good connection. It writes only into `/rool-drive` and leaves
everything else alone. Python 3.8 or later; standard library only; no `pip`.

The build keeps its own durable copy at `/rool-drive/Good Teaching/refresh.py`,
so "Refresh from repo" is always one command. That copy is mirrored like any
other file: when the script changes in the repository, a refresh replaces it and
runs the new copy at once, so no machine runs a stale script. (A copy older than
December 2026 cannot update itself; replace it once by hand with the two
commands above.)

The refresh also mirrors the instruction documents into
`/rool-drive/Good Teaching/Docs/` and every prompt in `rool/prompts/` into
`/rool-drive/Good Teaching/Prompts/`.

**Then set up the machine's memory.** The data alone is not the library: four
objects go into core memory so they hold in every conversation. Follow step 4 of
`/rool-drive/Good Teaching/Prompts/Recreate Good Teaching Prompt.md` exactly; it
gives the collection, its fields and the bodies.

| Object | Kind | Body from |
|---|---|---|
| Good Teaching — house rules | rules | section 6 below (step 4 repeats it as plain text) |
| Good Teaching — library reference | reference | step 4 of the recreate prompt |
| Good Teaching — tone of voice | tone | `Prompts/Machine Settings.md`, box 1 |
| Good Teaching — custom instructions | instructions | `Prompts/Machine Settings.md`, "Core memory copy" |

The settings boxes in the Rool app cannot be set by a machine, which is why their
rules are in memory too; the four bodies fit the 8,000-byte core-memory budget.

## 3. Refresh from repo

```bash
python3 "/rool-drive/Good Teaching/refresh.py"
```

This is the whole of it. Under the surface it makes **two** requests to the GitHub
API, for the branch's latest commit and a listing of every file in it with its
blob id, compares that list with the
manifest written by the previous run, and downloads only the files whose id has
changed — plus any file that has appeared since, and deleting any that has gone.
A refresh that has nothing to do costs two requests and under a second; a refresh
that picks up a new magazine costs that plus the file itself.

Useful variations:

```bash
python3 refresh.py --check              # say what would change; write nothing
python3 refresh.py --branch change/69   # a branch other than main
python3 refresh.py --dest /tmp/gt       # somewhere other than /rool-drive
python3 refresh.py --quiet              # totals only
```

The manifest is only written after every file has been fetched, so a failed or
interrupted run is simply run again. Files are written through a temporary copy,
so a half-downloaded text file never lands in the library.

**Then bring the house rules in memory up to date.** The refresh mirrors the
instruction documents into `/rool-drive/Good Teaching/Docs/`, but it writes
files only; it cannot change the machine's memory. When `GoodTeaching.md` has
changed the refresh ends with a `HOUSE RULES CHANGED` line. Whenever it does,
re-read section 6 of `Good Teaching/Docs/GoodTeaching.md` and replace the house
rules held in memory with it (on Rool, `/space/library/house-rules.json`), so a
plain "Refresh from repo" is enough to carry a new rule to every machine. In the
same way, a `MEMORY CHANGED` line names the other memory objects whose source
changed (the recreate prompt or `Machine Settings.md`); redo step 4 of the
recreate prompt for those. The settings boxes in the Rool app are outside the
reach of any refresh, but memory carries their rules, so nobody has to paste.

**Re-run the checks after any refresh.** The refresh makes `ministry/index.json`
and `ministry/Index.md` again from the volumes each time, so they always agree.

**From .txt to .json.** Until the end of December 2026 `ministry/` held `.txt`
files. The first refresh after that takes them away and puts the `.json` files in
their place: the same volumes and pages, with speakers, articles and footnotes
already worked out. Nothing has to be done by hand except what the `HOUSE RULES
CHANGED` and `MEMORY CHANGED` lines ask for.

## 4. What to read next

`GoodTeaching.md` is the build. The detail for each folder sits beside it; read
the one that matches the work in hand. On an installed machine they are all in
`/rool-drive/Good Teaching/Docs/`; in the repository they are in `rool/docs/`.

| Document | Read it for |
|---|---|
| `bible.md` | `bible/` — the KJV and Darby files, the `@` citation syntax, and every flag of `expand.py` |
| `ministry.md` | `ministry/` — the layout of a volume, `index.json`, and every flag of `ministry.py` |
| `initials.md` | `initials/` — the index that the speakers' names come from |
| `hymns.md` | `hymns/` — the 13 tables in `hymns.json`, hymn citation syntax, and every flag of `hymns.py` |
| `magazines.md` | `magazines/` — the schema of the issue files. Written by the repository owner; not reproduced here |
| `prompts/` | Stand-alone prompts that rebuild each data set on a machine that has none of these files |
| `README.md` | The index of the above |

## 5. Checks, and the totals to expect

The installer runs these itself at the end of a build. They can be run by hand:

```bash
ls /rool-drive/ministry/*/*.json | wc -l                                # 389
jq '[.[] | .articles | length] | add' /rool-drive/ministry/index.json  # 13659
jq 'length' /rool-drive/ministry/index.json                            # 389
jq '.entries | length' /rool-drive/initials/jt.json                    # 8969
ls /rool-drive/magazines/*/*.json | wc -l                              # grows monthly; see below
python3 /rool-drive/ministry/ministry.py --who jt18 JT                 # James Taylor, New York
python3 /rool-drive/hymns/hymns.py --hymn 272                          # When I survey
python3 /rool-drive/bible/expand.py --trans Darby "@John 3: 16"        # For God so loved
```

The ministry totals change only when a volume is added. The refresh does not
compare them with fixed numbers; it checks that `index.json` and the volumes
agree, and prints the totals. Two particular cases:

- **the ministry count has risen** — a volume has been added; update the ministry
  figures in this file.
- **the magazine count has risen** — a new issue has been added each month;
  that is expected and nothing needs doing. Only a fall is worth investigating.

## 6. House rules

These are the working rules of the library. Put them into the machine's memory so
that they hold in every conversation, including one where nobody mentions them
(on Rool, `/space/library/house-rules.json`). When this section changes, a
refresh says so and the memory copy is replaced from it (section 3).

- **The text is the authority.** Tools resolve references; they do not correct
  them. Where a citation is a misprint in the source, say so and leave it.
- **Never guess a reference.** If a lookup returns nothing, give the article
  file and page and quote what the text actually says.
- **Cite the place.** Article title, file, page number. A quotation from these
  volumes without its page is not much use to a preacher or a student. Quote the
  page without braces — "page 23" or "p. 23", never `{23}`. In `gvw` the page
  numbers are article numbers, not printed pages: cite the volume and article
  title instead.
- **Name the servants with honour.** Brother, or brothers; never "man" or "men".
  In the ministry volumes, always "Mr Surname" — Mr Taylor, Mr Coates,
  Mr Gardiner — never the bare surname, in prose, citations and summaries alike,
  and never the first name alone. After the full name, "the brother" may be
  used. For a sister, Mrs, Miss or Sister with the surname.
- **Titles follow the medium.** In the ministry volumes a servant is Mr or
  Mrs/Miss with the surname — Mr Taylor — never the bare surname or the first
  name alone. In the magazines a servant is first name and surname as the
  magazine gives him — Alan Munro, Richard Brown — without an honorific. The
  rule follows the source, not the person.
- **Initials in dialogue are rendered without dots and in bold**: **JT**: …
- **Identify a speaker from the article's own list.** Every reading in `ministry/`
  lists its `speakers`, with name and place where they are known;
  `ministry.py --who jt18 WHB` looks one up. `either` means that more than one
  brother fits, and `uncertain` that the index is in doubt: say so. Initials
  without a name are given as printed. The same initials may be another brother in
  another volume, so never carry a name across. In an address no speaker is
  marked: it is the writer whose folder the file sits in.
- **Do not blend traditions.** Note the stream a source speaks from; where
  servants genuinely disagree, set out the positions fairly.
- **Articles, not "pieces".** The contents of a magazine issue are **articles**;
  so are the contents of a ministry volume. Never "piece", "item" or "entry".
  A meeting transcribed with several speakers is a **reading**; a single
  continuous address is an **address**. A hymn or a poem printed in an issue is
  still an article.
- **These rules prevail.** Where they and the machine's custom instructions in
  the Rool app differ, these rules bind: they are the current wording, kept so
  by a refresh; the settings box is only a copy.

## 7. Known quirks of the source

Not faults, and not to be "fixed":

- **Page numbers inside a paragraph** are written `{N}` where page N begins. Each
  paragraph's `page` is the page that it starts on.
- **Hymn references** are written with a backtick, number, colon, verse and a
  closing bracket: `` `272:4) ``. Verse 0 is the chorus. Seven references point
  above hymn 456 and cannot resolve; say they are outside the collection.
- **Scriptures read** at the beginning are in the article's `scriptures`. 7,511
  articles have them and all but three resolve. Those three are two misprints —
  `2 Corinthians 2:20-22`, a chapter with seventeen verses, and
  `1 John 2:28-3` — and one that is prose. Report them with the file; do not
  invent a reference.
- **`�`** is a letter lost from the J. N. Darby volumes before 2011, mostly in
  French and German words. Quote it as it stands and say that a letter is missing.
- **Greek** in the J. N. Darby volumes was turned into Greek letters by a script and
  has not been checked by a reader of Greek. Say so when a point rests on it.
- **"(see footnote)"** in `jnd43` to `jnd47`: the footnotes themselves are not in
  the text. Say so; do not supply one.
- **The article header volume is not the JT initials volume.** `jt27` may show
  "Volume 87" in its header — that is the Ministry-series numbering. For speakers,
  use the article's own list, or the filename number.

## 8. Troubleshooting

| Symptom | Cause | Remedy |
|---|---|---|
| `could not read the repository listing` | no network, or the branch name is wrong | check the branch; retry |
| `HTTP Error 404` on a `.py` file | that branch does not carry the scripts yet | copy the tool from `rool/tools/` by hand |
| `HTTP Error 403` after many runs | GitHub's unauthenticated limit of 60 listing requests an hour | wait an hour; normal refreshes use two |
| Downloads stall | connection dropped | run again; nothing partial was kept |
| Checks report a count mismatch | the repository changed | see section 5, then correct the total in this file |
| Space is short | a first build needs about 330 MB | `du -sh /rool-drive/*` shows where it went |

## 9. A different repository or branch

The defaults are `goodteaching/text` and `main`. Pass `--branch` for a branch, and
for a fork edit `REPO` at the top of `refresh.py`. Nothing else in the script is
repository-specific: the folder table `DIRS` and the tool table `FILES` are the
only places the layout appears.

## 10. Keeping this file true

This file is the contract. When the library changes — a new volume, a new
magazine series, a corrected tool — update the totals in section 1 and section 5
in the same commit, so that a build can be checked against what is written here
and the check means something.
