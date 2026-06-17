#!/usr/bin/env bash
# Verify your challenge work. Skips checks whose tools aren't installed.
#   ./scripts/verify.sh        # verify everything it can
#   ./scripts/verify.sh 01     # verify only challenge 1 (01, 02, or 03)
set -uo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
WHICH="${1:-all}"
PASS=0; FAIL=0; SKIP=0
ok()   { echo "  ✅ $1"; PASS=$((PASS+1)); }
bad()  { echo "  ❌ $1"; FAIL=$((FAIL+1)); }
skip() { echo "  ⏭️  $1 (skipped — tool not installed)"; SKIP=$((SKIP+1)); }

run_01() {
  echo "Challenge 01 — Terraform security"
  local dir="$ROOT/challenges/01-terraform-security"
  local f="$dir/main.tf"
  if [ ! -f "$f" ]; then
    echo "  ℹ️  No main.tf yet. Run: cp insecure-main.tf main.tf  (then fix it)"; return
  fi
  # Keyword checklist (always runs, no tools needed).
  grep -q 'public-read'      "$f" && bad "bucket still has 'public-read' ACL"            || ok "no public-read ACL"
  grep -q '"\*"'             "$f" >/dev/null
  grep -Eq 'Action[[:space:]]*=[[:space:]]*"\*"' "$f" && bad "IAM still allows Action = \"*\"" || ok "no Action = \"*\""
  grep -Eq 'from_port[[:space:]]*=[[:space:]]*22' "$f" && grep -q '0.0.0.0/0' "$f" && \
     awk '/from_port *= *22/{c=1} c&&/0.0.0.0\/0/{print; c=0}' "$f" | grep -q . \
     && bad "port 22 may still be open to 0.0.0.0/0 — double-check" || ok "SSH not obviously open to the world"
  if command -v terraform >/dev/null 2>&1; then
    ( cd "$dir" && terraform fmt -check >/dev/null 2>&1 ) && ok "terraform fmt" || bad "terraform fmt (run: terraform fmt)"
  else
    skip "terraform validate"
  fi
}

run_02() {
  echo "Challenge 02 — IAM policy analyzer"
  local dir="$ROOT/challenges/02-iam-policy-analyzer"
  if command -v pytest >/dev/null 2>&1 || python3 -c 'import pytest' 2>/dev/null; then
    ( cd "$dir" && python3 -m pytest -q >/tmp/v02.log 2>&1 ) && ok "pytest (all stages pass)" \
       || { bad "pytest — see details below"; tail -15 /tmp/v02.log | sed 's/^/     /'; }
  else
    skip "pytest (install: pip install -r requirements.txt)"
  fi
}

run_03() {
  echo "Challenge 03 — GitHub Actions hardening"
  local dir="$ROOT/challenges/03-github-actions-security"
  local f="$dir/deploy.yml"
  if [ ! -f "$f" ]; then
    echo "  ℹ️  No deploy.yml yet. Run: cp insecure-deploy.yml deploy.yml  (then fix it)"; return
  fi
  grep -q '@main'              "$f" && bad "action still pinned to @main (pin to a version/SHA)" || ok "actions not pinned to @main"
  grep -q 'aws_secret_access_key' "$f" && bad "still using long-lived AWS keys (use OIDC role)"  || ok "no long-lived AWS keys"
  grep -q 'branches:' "$f" && grep -q '"\*"' "$f" && bad "still triggers on all branches"        || ok "not deploying from every branch"
  if command -v yamllint >/dev/null 2>&1; then
    yamllint -d relaxed "$f" >/dev/null 2>&1 && ok "yamllint" || bad "yamllint (fix YAML formatting)"
  else
    skip "yamllint"
  fi
}

echo "════════════════════════════════════════"
case "$WHICH" in
  01|1) run_01 ;;
  02|2) run_02 ;;
  03|3) run_03 ;;
  all)  run_01; echo; run_02; echo; run_03 ;;
  *) echo "Usage: ./scripts/verify.sh [01|02|03|all]"; exit 2 ;;
esac
echo "════════════════════════════════════════"
echo "Passed: $PASS   Failed: $FAIL   Skipped: $SKIP"
[ "$FAIL" -eq 0 ]
