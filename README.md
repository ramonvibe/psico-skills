# psico-skills

Cinco skills de psicologia aplicada a produto digital, montadas a partir de 197 artigos (1952–2023).

- `skills/`: psico-design-pagina, psico-cta-conversao, psico-usabilidade, psico-criacao-produto, psico-distribuicao. Instaladas por symlink em `~/.claude/skills/`.
- `corpus/queries.tsv`: lista de artigos por tema. `fetch.py` baixa metadados e resumos (OpenAlex, Crossref, Semantic Scholar). `fulltext.py` e `oa_fetch.sh` baixam o texto completo aberto.
- `corpus/fichas/`: leitura crítica de cada artigo (achado, método, força A/B/C/D/X, conflitos, implicação). Cópia em `skills/*/references/fichas.md`.
- `corpus/raw/`: downloads brutos, não confiáveis.

Para incluir artigos: adicione linhas em `queries.tsv`, rode `python3 -I corpus/fetch.py corpus/queries.tsv corpus/corpus.jsonl` (ele retoma de onde parou) e gere as fichas do lote novo.
