# Prompts

Self-contained prompts for setting up a Rool Machine from public sources. Each
one is written to be pasted whole into a machine with no library and no files
from this repository, and each carries the scripts it needs inline, so nothing
has to be fetched from anywhere but `raw.githubusercontent.com`.

| Prompt | Builds |
|---|---|
| `Setting Up Scripture Text Prompt.md` | `bible/KJV.json`, `Darby.json`, `expand.py` |
| `Adding Hymn Search Prompt.md` | `hymns/hymns.json`, `hymns.py`, notes |
| `Adding JT Initials Prompt.md` | `ministry/jt_initials.json` from the spreadsheet (attach the .xlsx) |
| `Recreate Good Teaching Prompt.md` | The whole library on a fresh machine: the build, the checks, the memory objects (house rules, library reference) and a note on the machine settings |
| `Machine Settings.md` | The tone-of-voice and custom-instructions text for the Rool app's Settings → Customization (account-side, so no script can write them; pasting is optional), and the "Core memory copy" that the build puts into core memory instead |

Run them in that order: hymns and JT initials both assume the ministry texts are
already in place.

`Recreate Good Teaching Prompt.md` stands on its own and replaces the three above
on a new machine. It repeats the house rules from section 6 of `GoodTeaching.md`
word for word; section 6 is the authority, and a refresh warns
(`HOUSE RULES OUT OF STEP`) if the prompt drifts from it. Every file in this
folder is mirrored to `/rool-drive/Good Teaching/Prompts/` by every refresh.

The authoritative copies of the two scripts live in
`rool/instructions/scripts/`. The prompts embed them as they stood when written;
if a script is improved, update the matching prompt too.
