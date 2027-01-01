#!/usr/bin/env bash
set -e

cd "$(dirname "$0")"

# Optional commit message as argument, otherwise use a timestamped default
MSG="${1:-Update website ($(date '+%Y-%m-%d %H:%M'))}"

git status -s

# Only commit if there are changes
if [ -n "$(git status --porcelain)" ]; then
  git add -A
  git commit -m "$MSG"
  git push origin master
  echo "Deployed to GitHub Pages! Check Actions or https://nasehmajidi.github.io/"
else
  echo "No changes to commit."
fi