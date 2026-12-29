# Speakers' initials

Who the initials in a reading stand for. There is one file per servant, named
after his folder in `ministry/`. So far there is one: `initials/jt.json`, for
the J. Taylor, Sr volumes (8,969 entries, volumes 1–100, 1,547 distinct initials).

**The names are already in the volumes.** Each reading in `ministry/jt/` lists its
`speakers` with the name and place from this index, chosen by volume and page, and
`python3 ministry/ministry.py --who jt27 JT` looks one up. Use this file only to see
what lies behind a name, such as the codes in `notes`.

## The file

```json
{
 "writer": "jt",
 "source": "JT Initials Index Entries.xlsx (initials.pdf, JT volumes 1-100)",
 "entries": [
  {"volume": 1, "initials": "CHB", "name": "Charles H. Butler", "place": "N.Y., Staten Is",
   "pages": null, "notes": null, "index_page": 1}
 ]
}
```

`pages` is the page or pages of the volume where the initials occur, when the
index gives them. `index_page` is the page of the scanned index the entry came
from. Blanks are `null`.

## The rules it is used by (for `jt/` only)

- The volume is the number in the **filename**: `jt27` is Volume 27. Look up
  that volume and match the initials to get the name and place. The same
  initials can mean different brothers in different volumes, so never match on
  the initials alone.
- "Volume 87" printed in an article header is the Ministry-series number, which
  is a different thing. Ignore it here.
- In quoted dialogue, print initials **without dots and in bold** — `**JT**` —
  not `J.T.`.
- Match the full string: `WB-s` and `WB` are different entries.
- For a folder with no initials file, the speaker is the writer whose folder the
  file sits in. Give any other initials as printed. **Never guess a name.**

```bash
jq -r '.entries[] | select(.volume==27 and .initials=="JT") | "\(.name), \(.place)"' initials/jt.json
```

## Codes in `notes`

| Code | Meaning |
|---|---|
| `PAR` | the name is printed in brackets |
| `?N`, `?L` | the source marks the name, or the place, as uncertain |
| `NOLOC` | no place is printed |
| `BARE` | the initials are printed with no name and no place |
| `2ND` | a second person sharing the initials with the entry above |
| `PRE:x` | the page number is printed before the initials, in the form x |
| `INNAME` | the page number is printed in the name column |
| `TR:x` | the place is cut off at the edge of the scan; x is what was printed |
| `ALTLOC:x` | a second place is printed for this entry |
| `OVR` | the line is overprinted by the one next to it |
| `SIC:x` | printed as x, though spelt differently elsewhere |
