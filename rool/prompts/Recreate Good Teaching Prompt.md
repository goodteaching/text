# Recreate Good Teaching — one prompt

Paste the whole of the block below into a fresh Rool Machine that has nothing in
its drive and nothing in its memory. It rebuilds this machine: the four data sets,
the two lookup tools, the refresh script, the documentation, and the two memory
objects that carry the house rules and the library reference.

Nothing is attached and nothing is private: every byte comes from
`goodteaching/ministry` over `raw.githubusercontent.com`.

The machine needs the **pro** plan, or **plus** at a pinch. A first build is about
315 MB on disk (ministry 215 MB, magazines 75 MB, bible 22 MB, hymns 3.4 MB);
standard's 1 GB is tight once conversations and objects are counted.

---

## The prompt

```text
Build the Good Teaching library on this machine, from scratch, and set up its memory.

1. Fetch and follow the build document:
   https://raw.githubusercontent.com/goodteaching/ministry/main/dev/rool/instructions/GoodTeaching.md

   It is the whole instruction for the data: what gets built, the two commands
   that build it, the folder layout, the checks and the house rules. Do what it
   says. In short: download scripts/refresh.py, run it against /rool-drive, and
   keep a copy at "/rool-drive/Good Teaching/refresh.py" so "Refresh from repo"
   is one command.

2. Run the section 5 checks and report the numbers. Expect exactly:
   391 .txt files in ministry, 390 index entries, 13,662 articles,
   8,969 JT initials entries, 1,296 magazine issues (awiis 645, nom 651),
   hymns.py --hymn 272 -> "When I survey the wondrous cross",
   expand.py --trans Darby "@John 3: 16" -> "For God so loved the world".
   If a number differs, stop and say which one; do not adjust the target to fit.
   The repository is the authority: if a printed comment in the build document
   still shows an older magazine total, report the number you actually get.

3. Read the other documents in that folder as the work requires:
   Scripture Text.md (bible/, @ citation syntax, expand.py flags),
   Ministry Texts.md (file structure, article headings, page numbers, indexes),
   Hymns.md (the 13 tables, hymn citation syntax, hymns.py flags),
   magazines.md (issue schema). Keep all the .md files on the machine, in
   /rool-drive/Good Teaching/Docs/, since they are the manual.

4. Put the house rules, the library reference and the machine settings into
   machine memory, as a /space collection named "library" (schemaOrgType
   "CreativeWork") with fields name (string), kind (enum: rules, reference,
   tone, instructions), body (string), and four objects marked "core": true so
   they hold in every conversation. The settings boxes in the Rool app cannot
   be set by a machine, so memory carries their rules too. Write the first two
   bodies as given here:

   name: Good Teaching — house rules        kind: rules
   body:
The text is the authority. Tools resolve references; they do not correct them. Where a citation is a misprint in the source, say so and leave it.
Never guess a reference. If a lookup returns nothing, give the article file and line and quote what the text actually says.
Cite the place. Article title, file, page number. A quotation from these volumes without its page is not much use to a preacher or a student. Quote the page without braces — "page 23" or "p. 23", never {23}. In gvw the {N} markers are article numbers, not printed pages: cite the volume and article title instead.
Name the servants with honour. Brother, or brothers; never "man" or "men". In the ministry volumes, always "Mr Surname" — Mr Taylor, Mr Coates, Mr Gardiner — never the bare surname, in prose, citations and summaries alike, and never the first name alone. After the full name, "the brother" may be used. For a sister, Mrs, Miss or Sister with the surname.
Titles follow the medium. In the ministry volumes a servant is Mr or Mrs/Miss with the surname — Mr Taylor — never the bare surname or the first name alone. In the magazines a servant is first name and surname as the magazine gives him — Alan Munro, Richard Brown — without an honorific. The rule follows the source, not the person.
Initials in dialogue are rendered without dots and in bold: JT: …
Identify a speaker by volume, then initial. The volume is the number in the filename (jt27 is Volume 27); look that volume up in jt_initials.json and match the initials to get the name and locality. jt_initials.json is the initials index for the JT volumes and applies only to jt/ — for any other folder, the speaker is the writer whose folder the file sits in.
Do not blend traditions. Note the stream a source speaks from; where servants genuinely disagree, set out the positions fairly.
Articles, not "pieces". The contents of a magazine issue are articles; so are the contents of a ministry volume. Never "piece", "item" or "entry". A meeting transcribed with several speakers is a reading; a single continuous address is an address. A hymn or a poem printed in an issue is still an article.
These rules prevail. Where they and the machine's custom instructions in the Rool app differ, these rules bind: they are the current wording, kept so by a refresh; the settings box is only a copy.

   name: Good Teaching — library reference     kind: reference
   body:
LIBRARY (refreshed Mon 21 Dec 2026; totals re-verified and docs updated):
/rool-drive/ministry — 390 volumes, 13,662 articles, 16 writer folders (ajg cac chm dm fer grc gvw jbs jdg jgb jnd jr jt smc wj wjh), index.json, Index.md, authors.json (names by folder), volume_titles.json, jt_initials.json (8,969 entries, JT volumes 1-100 only). 391 txt files; dm/symbols/notes.txt is the crude exception, not in index.json.
/rool-drive/magazines — 1,296 issues: awiis/ (A Word in its Season, 645), nom/ (Notes of Ministry, 651).
/rool-drive/bible — KJV.json, Darby.json, expand.py. /rool-drive/hymns — hymns.json, index, hymns.py. 456 hymns EN/DE/IT/NL; 13 tables in hymns.json.
Full documentation: /rool-drive/Good Teaching/Docs/ (GoodTeaching.md build+checks, Ministry Texts.md, Scripture Text.md, Hymns.md, magazines.md).

TOOLS:
python3 /rool-drive/bible/expand.py --trans Darby "@John 3: 16"   (also --json, --dir; KJV default)
python3 /rool-drive/hymns/hymns.py --hymn 272                      (also --scan; verse 0 is the chorus)
Refresh from repo: python3 "/rool-drive/Good Teaching/refresh.py"  (--check to preview; manifest.json tracks blobs). Re-run the section-5 checks after any refresh.

READING THE TEXTS: index.json line is 1-based and points at the title, so sed -n '3,40p' file reads from the title. Find an article by index, not by grepping titles (they recur across volumes).
QUIRKS: jt_initials.json is the JT initials index and applies only to jt/ — for any other folder, the speaker is the writer whose folder the file sits in. Page numbers sit at the start of a page in the source as {N} — strip the braces when citing (p. 358); a line `{#…}` is a markdown volume-title heading, so print the title plainly (CHRIST IN US) and never the marker. Hymn references look like `272:4); 512 across the ministry, 505 resolve, seven point above hymn 456 and are outside the collection. @-lines are the Scriptures read under a title; 9,236 of them (8,667 before the gvw volumes, which add 502; the Gray volumes add 67). 8,627 of the original 8,667 resolve; the rest are misprints or prose — report them, never invent a reference. In index.json the gvw `pages` value equals its article count: not a real page count, do not cite it. In a jt/ file the number in the article header is the Ministry-series numbering, not the scribe volume; to identify a speaker use the filename number and jt_initials.json. If a refresh prints HOUSE RULES CHANGED, re-read section 6 of Good Teaching/Docs/GoodTeaching.md and replace the house rules in /space/library/house-rules.json with it. If it prints MEMORY CHANGED, redo step 4 of Good Teaching/Prompts/Recreate Good Teaching Prompt.md for the objects it names.

   The other two bodies come from /rool-drive/Good Teaching/Prompts/Machine
   Settings.md, which the build has just mirrored. Copy them exactly:

   name: Good Teaching — tone of voice          kind: tone
   body: the text of "Box 1 — Tone of voice", verbatim

   name: Good Teaching — custom instructions    kind: instructions
   body: the text of "Core memory copy", verbatim

   The four bodies together come to about 7,200 bytes, inside the 8,000-byte
   core-memory budget. Do not pad or paraphrase them.

5. Report back: the counts, the two tool test results, where the files are, and
   confirmation that the four memory objects are in place. Then try one real
   question against the library, such as "what did Mr Darby say about the
   atonement in jt27", citing article title, file and page.
```

---

## Afterwards

Refreshing is one command, and the same on the new machine as on this one:

```bash
python3 "/rool-drive/Good Teaching/refresh.py"          # update from repo
python3 "/rool-drive/Good Teaching/refresh.py" --check  # what would change
```

---

## Machine settings (copy by hand)

The two boxes in **Settings → Customization** — tone of voice and custom
instructions — live on the account side. Nothing on the machine's disk holds them,
so no build can read them out or re-apply them. Step 4 therefore puts their rules
into core memory, and pasting them into the boxes is optional.

The paste-ready text for both boxes is in
`/rool-drive/Good Teaching/Prompts/Machine Settings.md`, which every refresh
brings down.

The rules that shape behaviour belong in custom instructions, not the tone preset:
Reverential voice; servants and brothers, never "man"; Mr with the surname in the
ministry volumes, first name and surname in the magazines; the GitHub library
only, never outside sources; never speculate; cite title, file and page. Where the
custom instructions and the library's house rules in memory differ, the house rules
prevail.

Everything else is covered by the build: the house rules, library reference, tone
and custom instructions go in as core memory (step 4). The machine's name and any custom domain are set in
**Settings → General** after it is created.

## What is *not* in this prompt

- Anything from this machine's own conversations, papers or scratch work. The
  prompt builds the library and the rules, not this preacher's notes.
- `Papers/The Cloth Wholly of Blue.md`. It is this machine's own work; copy it by
  hand, or by sharing this folder, if it is wanted.
- The repository. The build clones nothing; it fetches files, and the refresh
  keeps them current against `main` (or `--branch`).
- **Settings → Customization** (tone of voice, custom instructions). These are
  account-side, not on the disk; the section above gives them as text to paste.