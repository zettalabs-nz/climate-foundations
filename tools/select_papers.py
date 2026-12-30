#!/usr/bin/env python3
"""Dry run of the paper-selection rule (protocol section 4.1) on the IPCC AR6 WGI chapter reference files.

Usage:
  python3 -I tools/select_papers.py <chapters dir> <output dir> [--fetch]

Without --fetch it uses only what the reference files hold. With --fetch it asks OpenAlex for the
abstract (where the file has none) and the citation count of works cited by a link's chapters,
caches the answers in <output dir>/openalex-cache.json, prints progress, and stops after 15 minutes.
"""
import collections
import json
import pathlib
import re
import sys
import time
import urllib.parse
import urllib.request

LINKS = [  # in order of precedence; phrase logic mirrors the table in protocol section 4.3
    ("Energy imbalance", [7], lambda t: any_of(t, ["energy imbalance", "heating rate", "heat inventory", "energy balanced and filled"]) or (has(t, "top of atmosphere") and has(t, "flux"))),
    ("Ocean heat", [2, 7, 9], lambda t: any_of(t, ["ocean heat content", "ocean heat uptake", "ocean warming"])),
    ("Climate sensitivity", [7], lambda t: any_of(t, ["climate sensitivity", "transient climate response"])),
    ("CO2 forcing", [7], lambda t: has(t, "radiative forcing") and any_of(t, ["co2", "carbon dioxide"])),
    ("CO2 record", [2, 5], lambda t: has(t, "atmospheric") and any_of(t, ["co2", "carbon dioxide"]) and any_of(t, ["record", "ice core", "measurements", "observatory"])),
    ("Temperature record", [2], lambda t: has(t, "surface temperature") and any_of(t, ["dataset", "data set", "analysis", "record", "gistemp", "hadcrut", "homogen"])),
    ("Past climate", [2], lambda t: any_of(t, ["paleoclimate", "palaeoclimate", "holocene", "last glacial maximum", "last millennium", "common era", "proxy"])),
    ("Projections", [1, 4], lambda t: any_of(t, ["projection", "projected"]) and any_of(t, ["temperature", "warming"])),
]


def norm(text):
    text = re.sub(r"</?sub>|</?sup>|\\[a-zA-Z]+|[${}_\\]", "", text or "")
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]+", " ", text.lower())).strip()


def has(text, phrase):
    # a phrase matches from the start of a word: "record" matches "records", "analysis" does not match "reanalysis"
    return re.search(r"(?<![a-z0-9])" + re.escape(phrase), text) is not None


def any_of(text, phrases):
    return any(has(text, p) for p in phrases)


def field(entry, name):
    m = re.search(r"^\s*%s\s*=\s*" % name, entry, re.M | re.I)
    if not m:
        return ""
    i = m.end()
    if i >= len(entry) or entry[i] not in '{"':
        return entry[i:entry.find("\n", i)].strip(" ,")
    close, depth, j = ("}" if entry[i] == "{" else '"'), 0, i
    while j < len(entry):
        c = entry[j]
        if entry[i] == "{":
            depth += (c == "{") - (c == "}")
            if depth == 0:
                break
        elif j > i and c == close and entry[j - 1] != "\\":
            break
        j += 1
    return entry[i + 1:j]


def load(chapters_dir):
    works = {}
    for f in sorted(pathlib.Path(chapters_dir).glob("IPCC_AR6_WGI_References_Chapter*.bib")):
        chapter = int(re.search(r"Chapter(\d\d)", f.name).group(1))
        text = f.read_text(encoding="utf-8", errors="replace")
        for entry in re.split(r"\n(?=@\w+\{)", text):
            m = re.match(r"@(\w+)\{", entry)
            if not m:
                continue
            title = field(entry, "title")
            doi = field(entry, "doi").lower().strip()
            doi = re.sub(r"^https?://(dx\.)?doi\.org/", "", doi)
            key = "doi:" + doi if doi else "title:" + norm(title)
            w = works.setdefault(key, {"doi": doi, "title": re.sub(r"[{}]", "", title), "abstract": "", "year": "", "type": m.group(1).lower(), "chapters": set(), "journal": ""})
            w["chapters"].add(chapter)
            w["abstract"] = w["abstract"] or field(entry, "abstract")
            w["year"] = w["year"] or field(entry, "year")
            w["journal"] = w["journal"] or re.sub(r"[{}\\]", "", field(entry, "journal"))
    return works


def fetch(works, wanted, cache_path, limit_seconds=900):
    cache = json.loads(cache_path.read_text()) if cache_path.exists() else {}
    todo = [k for k in wanted if works[k]["doi"] and k not in cache and not re.search(r"[|,\s]", works[k]["doi"])]
    start = time.time()
    for i in range(0, len(todo), 40):
        if time.time() - start > limit_seconds:
            print("time limit reached with %d left" % (len(todo) - i), flush=True)
            break
        batch = todo[i:i + 40]
        url = "https://api.openalex.org/works?per-page=50&select=doi,cited_by_count,abstract_inverted_index,publication_date&filter=doi:" + urllib.parse.quote("|".join(works[k]["doi"] for k in batch), safe="|/:.()-_;")
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "research-client/1.0"})
            with urllib.request.urlopen(req, timeout=40) as r:
                results = json.load(r)["results"]
        except Exception as e:  # keep going; the gap is reported
            print("batch %d failed: %s" % (i, e), flush=True)
            time.sleep(3)
            continue
        got = {}
        for res in results:
            d = (res.get("doi") or "").lower().replace("https://doi.org/", "")
            inv = res.get("abstract_inverted_index") or {}
            words = sorted((p, w) for w, ps in inv.items() for p in ps)
            got["doi:" + d] = {"cited_by": res.get("cited_by_count"), "abstract": " ".join(w for _, w in words), "date": res.get("publication_date")}
        for k in batch:
            cache[k] = got.get(k, {"missing": True})
        cache_path.write_text(json.dumps(cache))
        if (i // 40) % 10 == 0:
            print("openalex %d of %d, %.0f s" % (min(i + 40, len(todo)), len(todo), time.time() - start), flush=True)
        time.sleep(0.15)
    return cache


def main():
    chapters_dir, out = sys.argv[1], pathlib.Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    works = load(chapters_dir)
    link_chapters = sorted({c for _, cs, _ in LINKS for c in cs})
    in_scope = [k for k, w in works.items() if w["chapters"] & set(link_chapters)]
    print("works %d, cited by a link chapter %d, of those without abstract in the files %d" % (
        len(works), len(in_scope), sum(1 for k in in_scope if not works[k]["abstract"])), flush=True)
    cache = fetch(works, in_scope, out / "openalex-cache.json") if "--fetch" in sys.argv else (
        json.loads((out / "openalex-cache.json").read_text()) if (out / "openalex-cache.json").exists() else {})
    assigned, stats = collections.defaultdict(list), collections.Counter()
    for k in in_scope:
        w, c = works[k], cache.get(k, {})
        abstract = w["abstract"] or c.get("abstract", "")
        if not abstract:
            stats["matched on title only (no abstract anywhere)"] += 1
        text = norm(w["title"]) + " " + norm(abstract)
        for name, chapters, test in LINKS:
            if w["chapters"] & set(chapters) and test(text):
                assigned[name].append(k)
                break
    result = {}
    for name, _, _ in LINKS:
        rows = []
        for k in assigned[name]:
            w, c = works[k], cache.get(k, {})
            rows.append({"key": k, "title": w["title"], "year": w["year"], "journal": w["journal"], "type": w["type"],
                         "chapters": sorted(w["chapters"]), "chapter_count": len(w["chapters"]),
                         "cited_by": c.get("cited_by"), "date": c.get("date") or w["year"],
                         "abstract": (w["abstract"] or c.get("abstract", ""))[:1500]})
        rows.sort(key=lambda r: (-r["chapter_count"], -(r["cited_by"] or -1), str(r["date"])))
        result[name] = rows
        print("%-20s matched %4d; top chapter counts %s" % (name, len(rows), [r["chapter_count"] for r in rows[:8]]))
    early = [r for r in result["Projections"] if (r["year"] or "9999")[:4].isdigit() and int(r["year"][:4]) <= 2006]
    result["Projections, 2006 or earlier"] = early
    print("%-20s matched %4d" % ("Projections <=2006", len(early)))
    for k, v in stats.items():
        print(k, v)
    (out / "dry-run-ranked.json").write_text(json.dumps(result, indent=1))
    pilot = {}
    for label, pattern in [("GISTEMP or GISS in title", r"gistemp|giss "), ("EBAF or CERES in title", r"ebaf|ceres"), ("Earth heating rate / heat stored", r"earth s heating rate|heat stored in the earth")]:
        hits = [k for k, w in works.items() if re.search(pattern, norm(w["title"]) + " ")]
        matched = {k for rows in result.values() for k in [r["key"] for r in rows]}
        pilot[label] = [{"title": works[k]["title"], "year": works[k]["year"], "chapters": sorted(works[k]["chapters"]), "matched": k in matched} for k in hits]
        print("%s: in pool %d, matched by the rule %d" % (label, len(hits), sum(1 for k in hits if k in matched)))
    (out / "dry-run-pilot-papers.json").write_text(json.dumps(pilot, indent=1))


if __name__ == "__main__":
    main()
