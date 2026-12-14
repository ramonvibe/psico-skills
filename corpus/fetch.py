"""Baixa metadados + resumo de cada título em queries.tsv (OpenAlex; fallback Semantic Scholar e Crossref).
uso: python3 -I fetch.py queries.tsv saida.jsonl   (retoma de onde parou)"""
import json, re, sys, time, urllib.parse, urllib.request
from difflib import SequenceMatcher

import os
NO_OA = os.environ.get("NO_OA") == "1"
UA = {"User-Agent": "psico-skills-research/0.1"}

def get(url):
    for i in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
                return json.load(r)
        except Exception as e:
            if getattr(e, "code", None) == 404: return None
            time.sleep(2 + 3 * i)
    return None

norm = lambda s: re.sub(r"[^a-z0-9 ]", "", (s or "").lower())
sim = lambda a, b: SequenceMatcher(None, norm(a), norm(b)).ratio()

def openalex(q):
    url = "https://api.openalex.org/works?per-page=5&search=" + urllib.parse.quote(q)
    res = (get(url) or {}).get("results", [])
    if not res: return None
    w = max(res, key=lambda w: sim(w.get("title"), q) + min(w.get("cited_by_count", 0), 5000) / 50000)
    inv = w.get("abstract_inverted_index") or {}
    words = sorted((p, t) for t, ps in inv.items() for p in ps)
    oa = (w.get("best_oa_location") or {})
    return {"title": w.get("title"), "year": w.get("publication_year"), "doi": w.get("doi"),
            "cited_by": w.get("cited_by_count"), "venue": ((w.get("primary_location") or {}).get("source") or {}).get("display_name"),
            "authors": [a["author"]["display_name"] for a in w.get("authorships", [])[:4]],
            "abstract": " ".join(t for _, t in words), "oa_url": oa.get("pdf_url") or oa.get("landing_page_url")}

def crossref_search(q):
    d = get("https://api.crossref.org/works?rows=5&select=title,author,issued,DOI,container-title,is-referenced-by-count,abstract&query.bibliographic=" + urllib.parse.quote(q))
    items = ((d or {}).get("message") or {}).get("items") or []
    if not items: return None
    w = max(items, key=lambda w: sim((w.get("title") or [""])[0], q))
    return {"title": (w.get("title") or [""])[0], "year": ((w.get("issued") or {}).get("date-parts") or [[None]])[0][0],
            "doi": "https://doi.org/" + w["DOI"], "cited_by": w.get("is-referenced-by-count"),
            "venue": (w.get("container-title") or [None])[0], "authors": [f"{a.get('given','')} {a.get('family','')}".strip() for a in w.get("author", [])[:4]],
            "abstract": re.sub(r"<[^>]+>", " ", w.get("abstract") or "").strip(), "oa_url": None}

def s2(q):
    time.sleep(1.2)
    d = get("https://api.semanticscholar.org/graph/v1/paper/search/match?fields=title,abstract,tldr&query=" + urllib.parse.quote(q))
    p = ((d or {}).get("data") or [None])[0]
    if not p or sim(p.get("title"), q) < 0.8: return ""
    return p.get("abstract") or ((p.get("tldr") or {}).get("text") or "")

def crossref(doi):
    d = get("https://api.crossref.org/works/" + urllib.parse.quote(doi.replace("https://doi.org/", "")))
    return re.sub(r"<[^>]+>", " ", ((d or {}).get("message") or {}).get("abstract") or "").strip()

def main(src, dst):
    done = set()
    try: done = {json.loads(l)["query"] for l in open(dst)}
    except FileNotFoundError: pass
    with open(dst, "a") as out:
        for line in open(src):
            topic, q = line.rstrip("\n").split("\t")
            if q in done: continue
            r = (None if NO_OA else openalex(q)) or crossref_search(q) or {"title": None, "abstract": ""}
            r["match"] = round(sim(r.get("title"), q), 2)
            if len(r.get("abstract", "")) < 200 and r.get("doi"): r["abstract"] = crossref(r["doi"]) or r["abstract"]
            if len(r.get("abstract", "")) < 200: r["abstract"] = s2(q) or r["abstract"]
            out.write(json.dumps({"topic": topic, "query": q, **r}, ensure_ascii=False) + "\n"); out.flush()
            print(f"{r['match']:.2f} {len(r['abstract']):5d} {q[:70]}", flush=True)

main(*sys.argv[1:3])
