#!/usr/bin/env python3
"""Build or refresh the Good Teaching library from the GitHub repository.

  python3 refresh.py                      # build, or bring an existing build up to date
  python3 refresh.py --check              # say what would change; write nothing
  python3 refresh.py --branch change/69   # use a branch other than main
  python3 refresh.py --dest /tmp/gt       # build somewhere other than /rool-drive

How it works, in three steps:

  1. Two requests to the GitHub API find the branch's latest commit and list
     every file in it with its git blob id. These are the only things that
     touch the network on a refresh that has nothing to do.
  2. The list is compared with the manifest written by the previous run. Files
     whose blob id is unchanged are skipped entirely — they are never downloaded.
  3. New and changed files are fetched from raw.githubusercontent.com, at that
     commit, in
     parallel and written through a temporary file, so an interrupted run
     leaves no half-written text. Files deleted from the repository are deleted
     here too.

The first build downloads the whole data set once (roughly 300 MB); later
refreshes download only what has actually changed — a new magazine, a corrected
text file — and typically cost two API calls and a few seconds.

Stdlib only. Python 3.8 or later.
"""
import argparse, concurrent.futures as cf, json, os, sys, time, urllib.parse, urllib.request

REPO = "goodteaching/text"
API = "https://api.github.com/repos/{repo}/git/trees/{commit}?recursive=1"
HEAD = "https://api.github.com/repos/{repo}/commits/{branch}"
# fetched by commit, not branch name: raw.githubusercontent.com caches a branch
# for some minutes, so a refresh just after a push could store old content under
# the new blob id and never correct it
RAW = "https://raw.githubusercontent.com/{repo}/{commit}/{path}"
UA = {"User-Agent": "good-teaching-refresh/1.0"}

# repository folder -> folder under --dest
DIRS = [
    # the volumes as .json, made from the .txt files in the repository's ministry/
    ("ministry-json", "ministry"),
    ("hymns", "hymns"),
    ("bible", "bible"),
    ("magazines", "magazines"),
    ("initials", "initials"),
    # every prompt: the whole-machine build prompt, the text pasted into the Rool
    # app's settings, and the stand-alone prompts for each data set
    ("rool/prompts", "Good Teaching/Prompts"),
    # the instruction documents, mirrored so the machine reads the current wording
    ("rool/docs", "Good Teaching/Docs"),
]

# repository file -> destination path relative to --dest
FILES = [
    ("rool/tools/expand.py", "bible/expand.py"),
    ("rool/tools/hymns.py", "hymns/hymns.py"),
    ("rool/tools/ministry.py", "ministry/ministry.py"),
    # beside its texts here. The ministry index (index.json, Index.md) is not
    # fetched: ministry.py makes it from the volumes at the end of each refresh
    ("ministry/authors.json", "ministry/authors.json"),
    ("index/hymns.md", "hymns/Hymns Index.md"),
    ("rool/GoodTeaching.md", "Good Teaching/Docs/GoodTeaching.md"),
    ("rool/README.md", "Good Teaching/Docs/README.md"),
    # this script, so the durable copy never goes stale (see self_update)
    ("rool/tools/refresh.py", "Good Teaching/refresh.py"),
]

SELF = "Good Teaching/refresh.py"
# read now: when this is the durable copy, the refresh overwrites it
with open(os.path.abspath(__file__), "rb") as _f:
    RUNNING = _f.read()

# the document whose section 6 holds the house rules kept in the machine's memory
HOUSE_RULES = "Good Teaching/Docs/GoodTeaching.md"
# a prompt that repeats the house rules word for word, and must not drift from them
RECREATE_PROMPT = "Good Teaching/Prompts/Recreate Good Teaching Prompt.md"
# the other sources of the core memory objects (recreate prompt step 4)
MEMORY_SOURCES = {
    RECREATE_PROMPT: "library reference",
    "Good Teaching/Prompts/Machine Settings.md": "tone of voice, custom instructions",
}

NOTICED = [HOUSE_RULES, *MEMORY_SOURCES]

STATE_DIR, STATE_FILE = "Good Teaching", "manifest.json"


def get_json(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.load(r)


def get_bytes(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read()


def head_commit(branch):
    req = urllib.request.Request(HEAD.format(repo=REPO, branch=urllib.parse.quote(branch, safe="")),
                                 headers=dict(UA, Accept="application/vnd.github.sha"))
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read().decode().strip()


def listing(commit):
    """destination-relative path -> git blob id, straight from the tree API."""
    data = get_json(API.format(repo=REPO, commit=commit))
    if data.get("truncated"):
        sys.exit("the repository listing was truncated by GitHub; nothing was changed")
    out = {}
    for item in data["tree"]:
        if item["type"] != "blob":
            continue
        p = item["path"]
        if p.startswith("hymns/") and p.endswith((".txt", ".csv")):
            continue              # what hymns.json is made from; not needed here
        for prefix, folder in DIRS:
            if p.startswith(prefix + "/"):
                out[folder + "/" + p[len(prefix) + 1:]] = item["sha"]
                break
        else:
            for src, dest in FILES:
                if p == src:
                    out[dest] = item["sha"]
    return out


def write(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".part"
    with open(tmp, "wb") as f:
        f.write(data)
    os.replace(tmp, path)


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dest", default="/rool-drive", help="library root (default /rool-drive)")
    ap.add_argument("--branch", default="main", help="repository branch (default main)")
    ap.add_argument("--check", action="store_true", help="report only; write nothing")
    ap.add_argument("--quiet", action="store_true", help="totals only")
    args = ap.parse_args()

    dest = os.path.abspath(args.dest)
    state_path = os.path.join(dest, STATE_DIR, STATE_FILE)
    os.makedirs(os.path.dirname(state_path), exist_ok=True)

    previous = {}
    if os.path.exists(state_path):
        with open(state_path, encoding="utf-8") as f:
            previous = json.load(f).get("files", {})

    try:
        commit = head_commit(args.branch)
        current = listing(commit)
    except Exception as e:
        sys.exit(f"could not read the repository listing\n  {e}")

    def missing(rel):
        return not os.path.exists(os.path.join(dest, rel))

    new = sorted(p for p in current if p not in previous)
    changed = sorted(p for p in current
                     if p in previous and (previous[p] != current[p] or missing(p)))
    removed = sorted(p for p in previous if p not in current)
    todo = new + changed

    if args.check or not (todo or removed):
        summarise(new, changed, removed, len(current) - len(todo), args.check)
        if args.check:
            house_rules_notice(todo, previous, check_only=True)
        else:
            house_rules_notice(handed_over(dest), previous, dest=dest)
        return 0

    print(f"downloading {len(todo)} of {len(current)} files from {REPO} @ {args.branch} ...")
    done, failed = 0, []
    t0 = time.time()

    def grab(rel):
        url = RAW.format(repo=REPO, commit=commit,
                         path=urllib.parse.quote(source_path(rel)))
        return rel, get_bytes(url)

    with cf.ThreadPoolExecutor(max_workers=16) as pool:
        futures = {pool.submit(grab, rel): rel for rel in todo}
        for fut in cf.as_completed(futures):
            rel = futures[fut]
            try:
                _, data = fut.result()
                write(os.path.join(dest, rel), data)
                done += 1
                if not args.quiet and done % 50 == 0:
                    print(f"  {done}/{len(todo)}", flush=True)
            except Exception as e:
                failed.append((rel, str(e)))

    for rel in removed:
        target = os.path.join(dest, rel)
        if os.path.exists(target):
            os.unlink(target)
            d = os.path.dirname(target)
            while os.path.abspath(d) != dest and os.path.isdir(d) and not os.listdir(d):
                os.rmdir(d)
                d = os.path.dirname(d)

    for rel, _ in failed:
        current.pop(rel, None)
    manifest = {"repo": REPO, "branch": args.branch, "files": current,
                "updated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    with open(state_path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=1, sort_keys=True)

    if not args.quiet:
        print(f"  written in {time.time() - t0:.0f}s")
    summarise(new, changed, removed, len(current) - len(todo), False)
    written = [p for p in todo if p not in dict(failed)]
    # what the memory notices are about; they are printed last, where they are seen
    noticed = sorted(set(written if previous else []) | set(handed_over(dest)))

    if failed:
        optional = [f for f in failed if f[0] in (d for _, d in FILES)]
        for rel, err in optional:
            print(f"  note: {rel} could not be fetched ({err}); the data is "
                  f"installed but that tool must be copied by hand")
        failed = [f for f in failed if f not in optional]
    if failed:
        print(f"{len(failed)} file(s) could not be downloaded:")
        for rel, err in failed[:10]:
            print(f"  {rel}: {err}")
        print("run again to retry; they are left out of the manifest until then")
        house_rules_notice(noticed, previous, dest=dest)
        return 1
    ok = ministry_index(dest) and checks(dest)
    if SELF in written:
        self_update(dest, noticed)  # does not return if the script has changed
    house_rules_notice(noticed, previous, dest=dest)
    return 0 if ok else 1


def source_path(rel):
    for src, d in FILES:          # exact files first: bible/expand.py is not
        if d == rel:              # in the repository's bible/ folder
            return src
    for prefix, folder in DIRS:
        if rel.startswith(folder + "/"):
            return prefix + "/" + rel[len(folder) + 1:]
    raise KeyError(rel)


def summarise(new, changed, removed, same, check_only):
    if not new and not changed and not removed:
        print(f"already up to date — {same} files, nothing to do")
        return
    for label, group in (("new", new), ("changed", changed)):
        if not group:
            continue
        print(f"  {len(group)} {label}:")
        shown = [g for g in group if g.endswith((".txt", ".json"))] or group
        for rel in shown[:10]:
            print(f"    {'+' if label == 'new' else '~'} {rel}")
        if len(group) > 10:
            print(f"      ... and {len(group) - 10} more")
    for rel in removed[:10]:
        print(f"  - {rel} (gone from the repository)")
    if len(removed) > 10:
        print(f"      ... and {len(removed) - 10} more")
    print(("would write" if check_only else "wrote")
          + f" {len(new) + len(changed)}, deleted {len(removed)}; {same} unchanged")


def self_update(dest, noticed):
    """This script is mirrored like any other file. When the repository's copy
    has changed, run the new one once, so that anything it now mirrors or checks
    (and the old one did not) arrives in the same refresh. The new copy is told
    which files this one wrote, so that it can print the memory notices."""
    if os.environ.get("GT_REFRESH_REEXEC"):
        return                    # already the new copy; never loop
    new = os.path.join(dest, SELF)
    with open(new, "rb") as f:
        if f.read() == RUNNING:
            return                # e.g. a first build run from the same script
    print()
    print(f"refresh.py itself was updated from the repository; running the new copy")
    sys.stdout.flush()
    os.environ["GT_REFRESH_REEXEC"] = "1"
    os.environ["GT_REFRESH_WROTE"] = json.dumps([p for p in noticed if p in NOTICED])
    os.execv(sys.executable, [sys.executable, new] + sys.argv[1:])


def handed_over(dest):
    """The documents behind the core memory that the copy of this script before
    this one wrote, when that copy has just updated itself and started this one.
    Without this the notices about them would be missing from the end of the
    output, since nothing is left for this copy to write."""
    if not os.environ.get("GT_REFRESH_REEXEC"):
        return []
    if "GT_REFRESH_WROTE" in os.environ:
        return json.loads(os.environ["GT_REFRESH_WROTE"])
    # started by a copy from before 29 December 2026, which does not say: go by
    # the time the files were written
    def fresh(rel):
        path = os.path.join(dest, rel)
        return os.path.exists(path) and time.time() - os.path.getmtime(path) < 900
    return [p for p in NOTICED if fresh(p)]


def house_rules_bullets(text):
    """The bullets of section 6 of GoodTeaching.md, each with its whitespace
    collapsed, so they can be found in another document whatever its wrapping."""
    lines = text.splitlines()
    start = next((i for i, l in enumerate(lines) if l.startswith("## 6.")), None)
    if start is None:
        return []
    bullets = []
    for line in lines[start + 1:]:
        if line.startswith("## "):
            break
        if line.startswith("- "):
            bullets.append(line[2:].strip())
        elif bullets and line.startswith("  ") and line.strip():
            bullets[-1] += " " + line.strip()
    return [plain(b) for b in bullets]


def plain(text):
    """Whitespace collapsed and markdown emphasis and code marks dropped, so the
    prompt's plain-text copy of the rules compares equal to section 6."""
    return " ".join(text.replace("**", "").replace("`", "").split())


def house_rules_drift(dest):
    """Section 6 bullets that the recreate prompt no longer carries word for word."""
    rules, prompt = os.path.join(dest, HOUSE_RULES), os.path.join(dest, RECREATE_PROMPT)
    if not (os.path.exists(rules) and os.path.exists(prompt)):
        return []
    with open(rules, encoding="utf-8") as f:
        bullets = house_rules_bullets(f.read())
    with open(prompt, encoding="utf-8") as f:
        body = plain(f.read())
    return [b for b in bullets if b not in body]


def house_rules_notice(written, previous, check_only=False, dest=None):
    """The refresh writes files; it cannot reach the machine's memory. When the
    house rules document changes, say so loudly, so the agent running the
    refresh re-reads section 6 into memory (see GoodTeaching.md section 3)."""
    if dest and (HOUSE_RULES in written or RECREATE_PROMPT in written):
        drift = house_rules_drift(dest)
        if drift:
            print()
            print(f"HOUSE RULES OUT OF STEP: {RECREATE_PROMPT} no longer repeats")
            print(f"  section 6 of {HOUSE_RULES} word for word; {len(drift)} rule(s) differ,")
            print(f"  starting: {drift[0][:70]}...")
            print("  Section 6 is the authority. Fix the prompt in the repository.")
    if not previous:
        return                    # a first build sets up memory anyway
    changed = [(p, objs) for p, objs in MEMORY_SOURCES.items() if p in written]
    if changed:
        print()
        print(f"MEMORY {'WOULD CHANGE' if check_only else 'CHANGED'}: "
              + "; ".join(f"{objs} (from {p})" for p, objs in changed))
        print("  redo step 4 of the recreate prompt for those core memory objects,")
        print("  copying the bodies exactly.")
    if HOUSE_RULES not in written:
        return
    print()
    print(f"HOUSE RULES {'WOULD CHANGE' if check_only else 'CHANGED'}: {HOUSE_RULES}")
    print("  re-read its section 6 and replace the house rules held in the")
    print("  machine's memory with it (on Rool: /space/library/house-rules.json).")
    print("  The machine instructions in the Rool app's settings are not updated")
    print("  by a refresh; the owner pastes any change there by hand.")


def ministry_index(dest):
    """Make ministry/index.json and Index.md from the volumes just fetched."""
    script = os.path.join(dest, "ministry", "ministry.py")
    if not os.path.exists(script):
        return True
    import subprocess
    r = subprocess.run([sys.executable, script, "--index", "--dir", os.path.dirname(script)],
                       capture_output=True, text=True)
    if r.returncode:
        print(f"  the ministry index could not be made: {r.stderr.strip()[-200:]}")
    return r.returncode == 0


def checks(dest):
    ok = True
    idx = os.path.join(dest, "ministry", "index.json")
    if os.path.exists(idx):
        with open(idx, encoding="utf-8") as f:
            index = json.load(f)
        vols = len(index)
        arts = sum(len(v.get("articles", [])) for v in index.values())
        root = os.path.join(dest, "ministry")
        got = {w + "/" + f for w in os.listdir(root) if os.path.isdir(os.path.join(root, w))
               for f in os.listdir(os.path.join(root, w)) if f.endswith(".json")}
        print(f"  ministry: {len(got)} files, {vols} volumes, {arts} articles")
        # No expected totals here: they would need editing whenever text is added.
        # What must hold is that index.json and the volumes agree.
        unindexed = sorted(got - set(index))
        missing = sorted(set(index) - got)
        if unindexed:
            print(f"    ! {len(unindexed)} volume(s) not in index.json "
                  f"(e.g. {unindexed[0]}); run ministry/ministry.py --index")
            ok = False
        if missing:
            print(f"    ! {len(missing)} volume(s) in index.json have no file "
                  f"(e.g. {missing[0]})")
            ok = False
        import subprocess
        r = subprocess.run([sys.executable, os.path.join(root, "ministry.py"), "--who", "jt18", "JT"],
                           capture_output=True, text=True)
        good = "James Taylor" in r.stdout
        print("  speakers:", "JT in jt18 is James Taylor" if good else f"lookup failed ({r.stderr.strip()[:80]})")
        ok = ok and good
    ini = os.path.join(dest, "initials", "jt.json")
    if os.path.exists(ini):
        with open(ini, encoding="utf-8") as f:
            print(f"  initials: {len(json.load(f)['entries'])} entries for jt")
    mags = os.path.join(dest, "magazines")
    if os.path.isdir(mags):
        counts = {d: sum(1 for f in os.listdir(os.path.join(mags, d)) if f.endswith(".json"))
                  for d in sorted(os.listdir(mags)) if os.path.isdir(os.path.join(mags, d))}
        print(f"  magazines: {sum(counts.values())} issues ("
              + ", ".join(f"{d} {n}" for d, n in counts.items()) + ")")
    script = os.path.join(dest, "hymns", "hymns.py")
    if os.path.exists(script):
        import subprocess
        r = subprocess.run([sys.executable, script, "--hymn", "272"],
                           capture_output=True, text=True)
        good = "When I survey" in r.stdout
        print("  hymns:", "272 resolves" if good else f"lookup failed ({r.stderr.strip()[:80]})")
        ok = ok and good
    exp = os.path.join(dest, "bible", "expand.py")
    if os.path.exists(exp):
        import subprocess
        r = subprocess.run([sys.executable, exp, "--trans", "Darby", "@John 3: 16"],
                           capture_output=True, text=True)
        good = "For God so loved" in r.stdout or "loved the world" in r.stdout
        print("  bible:", "John 3:16 resolves" if good else "expander failed")
        ok = ok and good
    return ok


if __name__ == "__main__":
    sys.exit(main())
