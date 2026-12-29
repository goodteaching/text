# Indexes

Made by scripts: do not edit these by hand.

| File | What it lists | Made from |
|---|---|---|
| `ministry.json` | Every article: volume, title, line number, Scriptures read | `ministry/` |
| `ministry.md` | The volumes, by writer, in readable form | `ministry/` |
| `hymns.md` | Every hymn: number, first line, author, metre, categories | `hymns/hymns.json` |

`ministry.json` and `ministry.md` have to be rebuilt after any change to the
ministry texts, or the line numbers fall out of step. `index/build_index.py` in
the private `goodteaching/tools` repository does that.

The Rool library no longer uses these two: it makes its own index from
`ministry-json/`.
