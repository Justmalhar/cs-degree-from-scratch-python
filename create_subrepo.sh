#!/usr/bin/env bash
set -euo pipefail

# Config
GITHUB_USER="justmalhar"
BASE_DIR=".."   # where new repos will be created, relative to this script

# --- functions --------------------------------------------------------------

usage() {
  cat <<EOF
Usage:
  $(basename "$0") <repo-name> [--title "Title"] [--description "Desc"] [--private]

Examples:
  $(basename "$0") algorithms-from-scratch-python --title "Algorithms From Scratch"
  $(basename "$0") database-from-scratch-python --private

This will:
  1) Scaffold the repo via scaffold_subrepo.py
  2) Initialize git and create initial commit
  3) Create GitHub repo under ${GITHUB_USER}/<repo-name>
  4) Push main branch to GitHub
EOF
}

check_dep() {
  if ! command -v "$1" >/dev/null 2>&1; then
    echo "Missing dependency: $1" >&2
    exit 1
  fi
}

# --- parse args -------------------------------------------------------------

if [[ $# -lt 1 ]]; then
  usage
  exit 1
fi

REPO_NAME="$1"
shift || true

TITLE=""
DESCRIPTION=""
VISIBILITY="public"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --title)
      TITLE="$2"
      shift 2
      ;;
    --description)
      DESCRIPTION="$2"
      shift 2
      ;;
    --private)
      VISIBILITY="private"
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "Unknown argument: $1" >&2
      usage
      exit 1
      ;;
  esac
done

# --- checks -----------------------------------------------------------------

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PARENT_REPO_NAME="$(basename "$SCRIPT_DIR")"

echo "Parent repo: $PARENT_REPO_NAME"
echo "Scaffolding new subrepo: $REPO_NAME"
echo

check_dep python3
check_dep git
check_dep gh

echo "Checking GitHub CLI auth..."
gh auth status >/dev/null

TARGET_DIR="$(cd "$BASE_DIR" && pwd)/$REPO_NAME"

if [[ -e "$TARGET_DIR" && -n "$(ls -A "$TARGET_DIR" 2>/dev/null || true)" ]]; then
  echo "Target directory already exists and is not empty: $TARGET_DIR" >&2
  exit 1
fi

# --- 1. Scaffold via Python script ------------------------------------------

echo "==> Step 1/4: Scaffolding project structure"
python3 "$SCRIPT_DIR/scaffold_subrepo.py" \
  "$REPO_NAME" \
  ${TITLE:+--title "$TITLE"} \
  ${DESCRIPTION:+--description "$DESCRIPTION"} \
  --base-dir "$BASE_DIR"

echo

# --- 2. Initialize git and first commit -------------------------------------

echo "==> Step 2/4: Initializing git repo"

cd "$TARGET_DIR"

if [[ ! -d .git ]]; then
  git init -b main
fi

git add .
git commit -m "Initial scaffold for $REPO_NAME" >/dev/null

echo "Git repo initialized and first commit created."
echo

# --- 3. Create GitHub repo via gh -------------------------------------------

echo "==> Step 3/4: Creating GitHub repo ${GITHUB_USER}/${REPO_NAME}"

VISIBILITY_FLAG="--public"
if [[ "$VISIBILITY" == "private" ]]; then
  VISIBILITY_FLAG="--private"
fi

# This creates the repo on GitHub and sets origin
gh repo create "${GITHUB_USER}/${REPO_NAME}" \
  $VISIBILITY_FLAG \
  --source=. \
  --remote=origin \
  --push

echo "GitHub repo created and linked to 'origin'."
echo

# --- 4. Push main branch -----------------------------------------------------

echo "==> Step 4/4: Ensuring main branch is pushed"

git status
echo
echo "Pushing main to origin (if not already)..."
git push -u origin main >/dev/null 2>&1 || true

echo
echo "================================================================"
echo "Subrepo created and pushed."
echo "Local dir:   $TARGET_DIR"
echo "GitHub repo: https://github.com/${GITHUB_USER}/${REPO_NAME}"
echo "================================================================"