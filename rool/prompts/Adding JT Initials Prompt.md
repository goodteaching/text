# Prompt: add the JT initials index to a ministry library

For a Rool machine that already holds the ministry texts at `/rool-drive/ministry`
(with `index.json`). A machine built or refreshed from `GoodTeaching.md` already
has this index, and has the names in the volumes themselves, so it does not need
the prompt.

---

Add the JT initials index to my ministry library and start using it.

1. Download the index to `/rool-drive/initials/jt.json`:
   https://raw.githubusercontent.com/goodteaching/text/main/initials/jt.json
   Each item in `entries` has `volume`, `initials`, `name`, `place`, `pages`,
   `notes` and `index_page`; blanks are `null`. Expect 8,969 entries, 1,547
   distinct initials, volumes 1–100. Report those counts when done.

2. Read https://raw.githubusercontent.com/goodteaching/text/main/rool/docs/initials.md
   for the meaning of the codes in `notes`. Leave an entry uncertain rather than
   invent a name.

3. Then record these rules in my `ministry-library` memory (or equivalent), because
   they are how the initials are actually used:

   - The JT volume number is the number in the FILENAME: `jt27` = Volume 27,
     `jt43` = Volume 43. (Any "Volume 87" printed in an article header is the
     Ministry-series volume, a different number. Ignore it.)
   - To identify a speaker's initials: take the volume from the filename, look up
     that volume in `initials/jt.json`, and match the initials to get name and locality.
     Where the same code appears in several volumes, use the volume, then the printed
     page number, to choose.
   - `initials/jt.json` is the initials index for the JT volumes and applies only
     to `jt/` — for any other folder, the speaker is the writer whose folder the
     file sits in.
   - Quote dialogue as initials with no dots, in bold: **JT**: … (not J.T.).
   - Refer to the speakers as "brother" / "brothers", never "man" / "men", and
     always name a brother as "Mr Surname" (Mr Taylor), never the surname alone.
   - Cite file + article title + page number when answering from the texts.
     Quote the page without braces — "page 23" or "p. 23", never `{23}`.

4. Verify before finishing: print one known code per volume you sample (e.g. Volume 27
   → JT = James Taylor, New York), check a case where the same initials name two
   different brothers in different volumes, and show me some of the entries whose
   `notes` is not null so I can see where the transcription was uncertain.
