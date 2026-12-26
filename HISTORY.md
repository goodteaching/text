# Where this repository came from

The texts were kept in `goodteaching/ministry`, together with the programs, the website and the e-books, from July 2011 until December 2026. On 26 December 2026 `ministry` was divided into four repositories: `text` (this one), `tools`, `site` and `tunes`. The texts were moved here with every change ever made to them.

- Everything up to and including the merge of `ministry#105` is the history of `ministry`, in its original order, with only the files that belong here.
- The commits after that are the work of 24 to 26 December 2026 and later.

In commit messages, `ministry#N` means issue or pull request N of `ministry`. A `#` with a longer number is a support ticket on the old goodteaching.org help desk.

Commit dates and authors are the original ones. The commit ids are new, because removing files changes them. Email addresses on the commits from `ministry` are replaced by GitHub's private ones.

## Moved

| In `ministry` | Here |
|---|---|
| `dev/text/ministry`, `hymns`, `bible`, `magazines` | `ministry/`, `hymns/`, `bible/`, `magazines/` |
| `dev/text/ministry/index.json` and `Index.md` | `index/ministry.json` and `index/ministry.md` |
| `dev/rool/instructions` | `rool/` |

## Only in the history

Three early hymn files were replaced by the hymn data in October 2026, before the move: `hymns/deutsch/deutsch_hymn.txt`, `hymns/italian/italian.txt` and `hymns/italian/italian2.txt`. To see one:

```
git log --oneline -- hymns/italian/italian.txt
git show <commit>^:hymns/italian/italian.txt
```

Use the newest commit that the first command lists.

## Left out, and why

| What | Why |
|---|---|
| Word, Excel and PDF working files, and scans | Working files, not texts. The owner keeps them outside any repository |
| EPUB and Kindle files | Made from the texts, and can be made again |
| `dev/text/ministry/dm` and `jt/Document.txt` | Notes, not ministry |
| The build scripts | In `tools` |
