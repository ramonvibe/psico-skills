#!/usr/bin/env bash
# Agendado para 2026-11-24 20:00: cria ramonvibe/psico-skills (privado) e sobe main. Log em publicar.log.
set -euo pipefail
cd "$(dirname "$0")"
exec >>publicar.log 2>&1
echo "== $(date)"
git add -A
git diff --cached --quiet || git commit -qm "Atualiza skills e corpus"
if gh repo view ramonvibe/psico-skills >/dev/null 2>&1; then
  git remote get-url origin >/dev/null 2>&1 || git remote add origin https://github.com/ramonvibe/psico-skills.git
  git push -u origin main
else
  "$HOME/.local/bin/datas-fora-expediente.sh"
  gh repo create ramonvibe/psico-skills --private --source . --remote origin --push \
    --description "Skills de psicologia aplicada a produto digital (design, CTA, usabilidade, produto, distribuição)"
fi
gh repo view ramonvibe/psico-skills --json visibility,url
echo "OK"
