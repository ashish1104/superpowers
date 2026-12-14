#!/usr/bin/env bash
# Deterministic repository facts for the architecture review. Read-only.
set -u
ROOT="$(git rev-parse --show-toplevel 2>/dev/null || pwd)"
cd "$ROOT"
echo "## Revision"; git rev-parse --abbrev-ref HEAD 2>/dev/null; git rev-parse --short HEAD 2>/dev/null
echo; echo "## Worktree status"; git status --short 2>/dev/null | head -50
echo; echo "## Tracked files by extension (top 15)"
git ls-files 2>/dev/null | sed -E 's/.*\.([^./]+)$/\1/;t;s/.*/(none)/' | sort | uniq -c | sort -rn | head -15
echo; echo "## Largest tracked files (top 15, lines)"
git ls-files 2>/dev/null | while read -r f; do [ -f "$f" ] && printf "%s %s\n" "$(wc -l < "$f" 2>/dev/null)" "$f"; done | sort -rn | head -15
echo; echo "## Most-changed files, last 12 months (top 20)"
git log --since="12 months ago" --name-only --pretty=format: 2>/dev/null | grep -v '^$' | sort | uniq -c | sort -rn | head -20
echo; echo "## Test-like files"
git ls-files 2>/dev/null | grep -Ei '(^|/)(tests?|__tests__|spec)/|(_test|\.test|\.spec)\.' | wc -l
echo; echo "## Deployment / config candidates"
git ls-files 2>/dev/null | grep -Ei '(dockerfile|docker-compose|\.ya?ml$|\.toml$|\.tf$|Makefile|\.github/workflows|Procfile|crontab)' | head -40
echo; echo "## Manifests"
git ls-files 2>/dev/null | grep -Ei '(package\.json|pyproject\.toml|requirements.*\.txt|go\.mod|Cargo\.toml|pom\.xml|build\.gradle|Gemfile)$' | head -20
