#!/usr/bin/env bash
# One-time GitHub repository setup: settings, labels, branch protection.
# Idempotent: safe to run again.
#
# Usage:
#   scripts/setup-repo.sh                          # repo from git remote "origin"
#   REPO=owner/name scripts/setup-repo.sh
#   REQUIRED_CHECKS="unit,integration" scripts/setup-repo.sh   # once CI jobs exist
#
# Needs: gh (authenticated with admin rights on the repo).
set -euo pipefail

REPO="${REPO:-$(gh repo view --json nameWithOwner -q .nameWithOwner)}"
BRANCH="${BRANCH:-main}"
LABELS_FILE="$(dirname "$0")/../.github/labels.tsv"

echo "==> Repository: $REPO (protected branch: $BRANCH)"

echo "==> Settings: issues on, wiki off, squash + rebase merges, auto-delete branches"
# Merge commits off (linear history). Rebase merge stays on so TDD PRs keep
# their red/green/refactor commits; squash for everything else.
gh api -X PATCH "repos/$REPO" --silent \
  -F has_issues=true \
  -F has_projects=true \
  -F has_wiki=false \
  -F allow_merge_commit=false \
  -F allow_squash_merge=true \
  -F allow_rebase_merge=true \
  -F delete_branch_on_merge=true \
  -f squash_merge_commit_title=PR_TITLE \
  -f squash_merge_commit_message=PR_BODY

echo "==> Labels"
for default in bug documentation enhancement "good first issue" "help wanted" question; do
  gh label delete "$default" -R "$REPO" --yes >/dev/null 2>&1 || true
done
while IFS=$'\t' read -r name color description; do
  [[ -z "$name" || "$name" == \#* ]] && continue
  gh label create "$name" -R "$REPO" --color "$color" --description "$description" --force >/dev/null
  echo "    $name"
done < "$LABELS_FILE"

echo "==> Branch protection on $BRANCH"
if [[ -n "${REQUIRED_CHECKS:-}" ]]; then
  checks_json=$(printf '%s' "$REQUIRED_CHECKS" | jq -R 'split(",") | map({context: .})')
  status_checks="{\"strict\": true, \"checks\": $checks_json}"
else
  status_checks="null"
fi

gh api -X PUT "repos/$REPO/branches/$BRANCH/protection" --silent --input - <<EOF
{
  "required_status_checks": $status_checks,
  "enforce_admins": false,
  "required_pull_request_reviews": {
    "dismiss_stale_reviews": true,
    "required_approving_review_count": 1
  },
  "restrictions": null,
  "required_linear_history": true,
  "allow_force_pushes": false,
  "allow_deletions": false,
  "required_conversation_resolution": true
}
EOF

echo "==> Done."
if [[ -z "${REQUIRED_CHECKS:-}" ]]; then
  echo "    No required status checks yet. Re-run with REQUIRED_CHECKS=<job names> once CI exists."
fi
