# psico-skills

*EN:* Five Claude Code skills that answer product questions with evidence. Each one distills peer-reviewed papers (197 in total, 1952–2023) into rules with an evidence grade (A = corrected meta-analysis or multi-lab replication … X = failed to replicate), and calls out popular myths that did not replicate. Topics: page design, CTA and conversion, usability, product and habit, distribution and word of mouth. Install: clone the repo and symlink each folder in `skills/` into `~/.claude/skills/`.

Cinco skills de psicologia aplicada a produto digital, montadas a partir de 197 artigos (1952–2023).

- `skills/`: psico-design-pagina, psico-cta-conversao, psico-usabilidade, psico-criacao-produto, psico-distribuicao. Instaladas por symlink em `~/.claude/skills/`.
- `corpus/queries.tsv`: lista de artigos por tema. `fetch.py` baixa metadados e resumos (OpenAlex, Crossref, Semantic Scholar). `fulltext.py` e `oa_fetch.sh` baixam o texto completo aberto.
- `corpus/fichas/`: leitura crítica de cada artigo (achado, método, força A/B/C/D/X, conflitos, implicação). Cópia em `skills/*/references/fichas.md`.
- `corpus/raw/`: downloads brutos, não confiáveis.

Para incluir artigos: adicione linhas em `queries.tsv`, rode `python3 -I corpus/fetch.py corpus/queries.tsv corpus/corpus.jsonl` (ele retoma de onde parou) e gere as fichas do lote novo.
