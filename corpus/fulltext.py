"""Para cada artigo do corpus, procura texto completo aberto no Europe PMC e salva em fulltext/<n>.txt.
uso: python3 -I fulltext.py corpus.jsonl fulltext/"""
import json, os, re, sys, time, urllib.parse, urllib.request
from difflib import SequenceMatcher
from xml.etree import ElementTree as ET

def get(url, raw=False):
    for i in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "psico-skills-research/0.1"}), timeout=40) as r:
                b = r.read()
                return b if raw else json.loads(b)
        except Exception as e:
            if getattr(e, "code", None) == 404: return None
            time.sleep(3)

norm = lambda s: re.sub(r"[^a-z0-9 ]", "", (s or "").lower())
EP = "https://www.ebi.ac.uk/europepmc/webservices/rest/"

def one(n, line, dst):
        r = json.loads(line); out = os.path.join(dst, f"{n:03d}.txt")
        if os.path.exists(out) or not r.get("title"): return
        title = re.sub(r'["()]', " ", r["title"])
        d = get(EP + "search?format=json&resultType=lite&pageSize=3&query=" + urllib.parse.quote(f'TITLE:"{title}"'))
        hits = [h for h in ((d or {}).get("resultList") or {}).get("result", [])
                if h.get("pmcid") and h.get("inEPMC") == "Y" and SequenceMatcher(None, norm(h.get("title")), norm(r["title"])).ratio() > 0.85]
        if not hits: return
        xml = get(EP + hits[0]["pmcid"] + "/fullTextXML", raw=True)
        if not xml: return
        try: body = ET.fromstring(xml).find(".//body")
        except ET.ParseError: return
        if body is None: return
        text = re.sub(r"\s+", " ", " ".join(body.itertext())).strip()
        open(out, "w").write(f"# {r['title']} ({r.get('year')})\n\n{text}\n")
        print(n, len(text), r["title"][:70], flush=True)

def main(src, dst):
    from concurrent.futures import ThreadPoolExecutor
    os.makedirs(dst, exist_ok=True)
    with ThreadPoolExecutor(8) as ex:
        list(ex.map(lambda a: one(*a, dst), enumerate(open(src), 1)))

main(*sys.argv[1:3])
