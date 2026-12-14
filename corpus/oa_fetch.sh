#!/usr/bin/env bash
# uso: oa_fetch.sh <n> <url>  -> fulltext/<n>.txt se conseguir texto útil
n=$(printf %03d "$1"); u=$2; f=raw/$n
pmc=$(grep -oE 'PMC[0-9]+|pmc/articles/[0-9]+' <<<"$u" | grep -oE '[0-9]+$')
if [ -n "$pmc" ]; then
  curl -sL --max-time 90 "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC$pmc/fullTextXML" -o "$f.xml"
  python3 -I -c "import re,sys;s=open(sys.argv[1],errors='ignore').read();b=s.split('<body',1)[-1];print(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',b)))" "$f.xml" > "$f.txt"
else
  curl -sL --max-time 90 -A "Mozilla/5.0" "$u" -o "$f.bin"
  if head -c4 "$f.bin" | grep -q '%PDF'; then pdftotext -l 40 "$f.bin" "$f.txt" 2>/dev/null
  else python3 -I -c "import re,sys;s=open(sys.argv[1],errors='ignore').read();s=re.sub(r'(?s)<(script|style).*?</\1>',' ',s);print(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',s)))" "$f.bin" > "$f.txt"; fi
fi
sz=$(wc -c < "$f.txt" 2>/dev/null || echo 0)
if [ "$sz" -gt 15000 ]; then { echo "# fonte: $u"; echo; cat "$f.txt"; } > "fulltext/$n.txt"; echo "OK $n $sz"; else echo "BAD $n $sz $u"; fi
