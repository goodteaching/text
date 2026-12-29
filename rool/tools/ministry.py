#!/usr/bin/env python3
"""Read and search the ministry volumes: the .json files beside this script.

  ./ministry.py --search heavenly calling              paragraphs with every word
  ./ministry.py --search "heavenly calling" --exact    the phrase as it stands
  ./ministry.py --search priesthood --in jt18          one volume; --in jt for one writer
  ./ministry.py --search priesthood --speaker CAC      only what these initials say
  ./ministry.py --titles "supper"                      articles by title
  ./ministry.py --read "Hebrews 9"                     articles where this Scripture was read
  ./ministry.py --volume jt18                          the articles in a volume
  ./ministry.py --article jt18 3                       a whole article, by its number
  ./ministry.py --page jt18 248                        a page
  ./ministry.py --who jt18 WHB                         who the initials stand for
  ./ministry.py --index                                rebuild index.json and Index.md

Every result carries its article title, file and page. Add --json for the data itself.
Stdlib only. Python 3.8 or later.
"""
import argparse, json, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent


def resolve_data_dir(explicit):
    """The folder with <writer>/<volume>.json: this script's own on a Rool drive,
    ministry-json/ in the repository."""
    if explicit:
        return pathlib.Path(explicit)
    for base in (HERE, *HERE.parents):
        for r in (".", "ministry-json", "ministry"):
            if (base / r / "jt" / "jt1.json").exists():
                return base / r
    return HERE


def key(path):
    m = re.match(r"([a-z]+)(\d+)$", path.stem)
    return (m.group(1), int(m.group(2))) if m else (path.stem, 0)


def files(root, where=None):
    got = sorted((p for p in root.glob("*/*.json") if re.fullmatch(r"[a-z]+\d+", p.stem)), key=key)
    if where:
        w = where.lower().split("/")[-1]
        w = re.sub(r"\.(json|txt)$", "", w)
        got = [p for p in got if w in (p.stem, p.parent.name)]
        if not got:
            sys.exit("no volume or writer called %s" % where)
    return got


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def rel(d):
    return "%s/%s%d.json" % (d["writer"], d["writer"], d["volume"])


def plain(t):
    """The words alone: no italics, page or footnote marks."""
    t = re.sub(r"\s*\{\d+\}\s*", " ", re.sub(r"\[\^\d+\]", "", t))
    return re.sub(r"\s+", " ", t.replace("*", "").replace("@", "").replace("—", " — ")).strip()


NOISE = re.compile(r"[^\w\s—]|_")


def fold(t):
    return re.sub(r"[^\w\s]|_", "", plain(t).replace("—", " ")).casefold().split()


def title(a):
    return plain(a["title"]) if a["title"] else "(before the first article)"


BOOK = re.compile(r"(?:[1-3] )?[A-Z][A-Za-z]+(?: of [A-Z][a-z]+)?(?= ?\d)")


def read_at(a):
    """The Scriptures read, each with its book: 'Matthew 16:13-20; 28:16-20' names Matthew twice.
    A range without a chapter ('84-89') may be verses of the chapter before, so it is left as it is."""
    out, book = [], None
    for s in a.get("scriptures", []):
        found = BOOK.findall(s)
        if not found and book and re.match(r"\d+(:|$)", s):
            s = book + " " + s
        out.append(s)
        book = found[-1] if found else book
    return out


def full_title(a):
    return (plain(a["group"]) + " — " if a.get("group") else "") + title(a)


def volume(d):
    t = re.sub(r"^Volume %d\b[\s:.-]*" % d["volume"], "", d["title"])
    return "%s volume %d%s" % (d["author"], d["volume"], ' "%s"' % t if t else "")


def place(d, a, page):
    """File, article title, volume and page. G. V. Wigram's files have no printed pages, so no page."""
    s = '%s, "%s", %s' % (rel(d), full_title(a), volume(d))
    return s if d["writer"] == "gvw" else s + ", page %d" % page


def who(a, ini):
    """The speaker as the article's own list has him; never a guess."""
    s = next((x for x in a.get("speakers", []) if x["initials"] == ini), None)
    one = lambda x: x["name"] + (", " + x["place"] if x.get("place") else "") + (" (uncertain in the index)" if x.get("uncertain") else "")
    if s and "name" in s:
        return one(s)
    if s and "either" in s:
        return "either " + " or ".join(one(x) for x in s["either"])
    return ""


def page_at(q, words):
    """The page a paragraph's match stands on, when the paragraph runs over a page."""
    page, seen = q["page"], []
    for i, bit in enumerate(re.split(r"\{(\d+)\}", q["text"])):
        if i % 2:
            page = int(bit)
        else:
            seen += fold(bit)
            if all(any(w in s for s in seen) for w in words):
                return page
    return q["page"]


def notes(q):
    return [dict(m, number=n) for n, m in q.get("notes", {}).items()]


def search(root, a):
    want = fold(" ".join(a.search))
    if not want:
        sys.exit("nothing to search for")
    phrase = " " + " ".join(want) + " "
    for path in files(root, getattr(a, "in")):
        d = load(path)
        for art in d["articles"]:
            for q in art["paragraphs"]:
                if a.speaker and q.get("speaker") != a.speaker.replace(".", ""):
                    continue
                for t, note in [(q, None)] + ([] if a.speaker else [(m, m["number"]) for m in notes(q)]):
                    near = NOISE.sub("", t["text"]).casefold()
                    if not all(w in near for w in want):       # quick, before the careful look
                        continue
                    f = fold(t["text"])
                    if (phrase in " " + " ".join(f) + " ") if a.exact else all(w in f for w in want):
                        yield d, art, t, note


def show(q, a):
    """A paragraph for reading: speaker in bold without dots, pages as [page 23]."""
    ini = q.get("speaker") if not q.get("same_speaker") else None
    t = re.sub(r"\{(\d+)\}", r"[page \1]", q["text"])
    if q.get("heading"):
        return "### " + t
    if q.get("loose_note"):
        t = "(footnote) " + t
    return ("**%s**: " % ini if ini else "") + t


def print_article(d, a, only=None):
    print("# " + full_title(a))
    print("%s — %s" % (volume(d), rel(d)))
    if d["writer"] != "gvw":
        print("pages %d to %d" % tuple(a["pages"]))
    if a.get("place") or a.get("date"):
        print(", ".join(x for x in (a.get("place"), a.get("date")) if x))
    if a.get("group_note"):
        print(a["group_note"])
    if a.get("scriptures"):
        print("Scriptures read: " + "; ".join(read_at(a)))
    named = [(s["initials"], who(a, s["initials"])) for s in a.get("speakers", [])]
    if any(n for _, n in named):
        print("Speakers: " + "; ".join("%s = %s" % (i, n) if n else i for i, n in named))
    print()
    last = None
    for q in a["paragraphs"]:
        if only is not None and only not in pages_of(q):
            continue
        if q["page"] != last and d["writer"] != "gvw":
            print("[page %d]" % q["page"])
        last = max(pages_of(q))
        if q.get("same_speaker") and only is not None and q is next(x for x in a["paragraphs"] if only in pages_of(x)):
            print("(%s still speaking)" % q["speaker"])
        print(show(q, a) + "\n")
        for m in notes(q):
            print("[^%s]: %s\n" % (m["number"], m["text"]))
    for m in notes(a) if only is None else []:
        print("[^%s] (to the title): %s\n" % (m["number"], m["text"]))


def pages_of(q):
    return {q["page"]} | {int(x) for x in re.findall(r"\{(\d+)\}", q["text"])}


def one_volume(root, name):
    got = files(root, name)
    if len(got) != 1:
        sys.exit("name one volume, such as jt18")
    return load(got[0])


def index(root):
    """index.json and Index.md, made from the volumes so that they always agree with them."""
    out, md, writer = {}, ["# Ministry — index", "", "Made by `ministry.py --index` from the volumes in this folder: do not edit.",
                           "Full titles, Scriptures and lines are in `index.json`.", ""], None
    for path in files(root):
        raw = path.read_text(encoding="utf-8")
        d = json.loads(raw)
        at = [i for i, l in enumerate(raw.split("\n"), 1) if l.startswith('  "number": ')]
        arts = [dict(number=a["number"], title=title(a), file=rel(d), line=n, group=a.get("group", ""), page=a["pages"][0],
                     scripture="; ".join(BOOK.sub(r"@\g<0>", s) for s in read_at(a)), place=a.get("place", ""),
                     date=a.get("date", ""), reading="speakers" in a)
                for a, n in zip(d["articles"], at) if a["title"]]
        out[rel(d)] = dict(volume_title=d["title"], author=d["author"], pages=d["last_page"], articles=arts)
        if d["writer"] != writer:
            writer = d["writer"]
            md += ["", "## %s — %s" % (writer, d["author"]), ""]
        md.append("- **%s** (%d articles%s) — `%s`" % (d["title"], len(arts),
                  "" if writer == "gvw" else ", %d pages" % d["last_page"], rel(d)))
    for name, text in (("index.json", json.dumps(out, ensure_ascii=False, indent=1)), ("Index.md", "\n".join(md) + "\n")):
        tmp = root / (name + ".part")
        tmp.write_text(text, encoding="utf-8")
        tmp.replace(root / name)
    return len(out), sum(len(v["articles"]) for v in out.values())


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--search", nargs="+", metavar="WORD")
    g.add_argument("--titles", metavar="WORDS")
    g.add_argument("--read", metavar="SCRIPTURE")
    g.add_argument("--volume", metavar="VOLUME")
    g.add_argument("--article", nargs=2, metavar=("VOLUME", "NUMBER"))
    g.add_argument("--page", nargs=2, metavar=("VOLUME", "PAGE"))
    g.add_argument("--who", nargs=2, metavar=("VOLUME", "INITIALS"))
    g.add_argument("--index", action="store_true")
    ap.add_argument("--in", metavar="WHERE", help="a writer (jt) or a volume (jt18)")
    ap.add_argument("--exact", action="store_true", help="the words together, in this order")
    ap.add_argument("--speaker", metavar="INITIALS")
    ap.add_argument("--limit", type=int, default=20, help="results to print (default 20; 0 for all)")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--dir", help="folder holding the volumes")
    a = ap.parse_args()
    root = resolve_data_dir(a.dir)

    if a.index:
        print("%d volumes, %d articles" % index(root))
        return 0

    if a.search or a.titles or a.read:
        hits, total = [], 0
        if a.search:
            for d, art, q, note in search(root, a):
                total += 1
                if a.limit and total > a.limit:
                    continue
                page = page_at(q, fold(" ".join(a.search)))
                ini = q.get("speaker", "")
                hits.append(dict(file=rel(d), article=art["number"], title=full_title(art), author=d["author"], page=page,
                                 cite=place(d, art, page) + (", footnote" if note else ""), speaker=ini,
                                 speaker_name=who(art, ini) if ini else "", text=q["text"]))
        else:
            want = fold(a.titles or a.read)
            pat = re.compile(r"\b" + re.escape(plain(a.read)) + r"(?!\d)", re.I) if a.read else None
            for p in files(root, getattr(a, "in")):
                d = load(p)
                for art in d["articles"]:
                    if (pat.search("; ".join(read_at(art))) if pat else art["title"] and all(w in fold(full_title(art)) for w in want)):
                        total += 1
                        if not a.limit or total <= a.limit:
                            hits.append(dict(file=rel(d), article=art["number"], title=full_title(art), author=d["author"], page=art["pages"][0],
                                             cite=place(d, art, art["pages"][0]), scriptures=read_at(art)))
        if a.json:
            print(json.dumps(dict(total=total, results=hits), ensure_ascii=False, indent=1))
        else:
            for h in hits:
                print("%s (article %d)" % (h["cite"], h["article"]))
                if h.get("speaker"):
                    print("  **%s**%s" % (h["speaker"], " = " + h["speaker_name"] if h["speaker_name"] else ""))
                print("  " + (h["text"] if "text" in h else "; ".join(h["scriptures"])) + "\n")
            print("%d found%s" % (total, ", %d shown (--limit 0 for all)" % len(hits) if total > len(hits) else ""))
        return 0 if total else 1

    d = one_volume(root, (a.volume and [a.volume] or a.article or a.page or a.who)[0])
    if a.volume:
        if a.json:
            print(json.dumps([{k: v for k, v in x.items() if k != "paragraphs"} for x in d["articles"]], ensure_ascii=False, indent=1))
            return 0
        print("%s — %s" % (volume(d), rel(d)))
        for x in d["articles"]:
            print("%4d  %s%s%s" % (x["number"], full_title(x), "" if d["writer"] == "gvw" else ", page %d" % x["pages"][0],
                                   " (reading)" if "speakers" in x else ""))
        return 0
    if a.article:
        got = [x for x in d["articles"] if str(x["number"]) == a.article[1]]
        if not got:
            sys.exit("%s has articles 1 to %d" % (rel(d), len(d["articles"])))
        print(json.dumps(got[0], ensure_ascii=False, indent=1)) if a.json else print_article(d, got[0])
        return 0
    if a.page:
        if not a.page[1].isdigit():
            sys.exit("a page is a number")
        n = int(a.page[1])
        got = [x for x in d["articles"] if any(n in pages_of(q) for q in x["paragraphs"]) or x["pages"][0] == n]
        if not got:
            sys.exit("%s has nothing on page %d (the last page is %d)" % (rel(d), n, d["last_page"]))
        if a.json:
            print(json.dumps([dict(x, paragraphs=[q for q in x["paragraphs"] if n in pages_of(q)]) for x in got], ensure_ascii=False, indent=1))
        else:
            for x in got:
                print_article(d, x, only=n)
        return 0
    ini, seen = a.who[1].replace(".", ""), {}
    for x in d["articles"]:
        if any(s["initials"] == ini for s in x.get("speakers", [])):
            seen.setdefault(who(x, ini) or "no name in the index", []).append(x)
    if not seen:
        print("%s does not speak in %s" % (ini, rel(d)))
        return 1
    for name, xs in seen.items():
        print("%s in %s: %s" % (ini, rel(d), name))
        print("  in article" + ("s " if len(xs) > 1 else " ") + ", ".join(str(x["number"]) for x in xs))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except BrokenPipeError:
        sys.exit(0)
