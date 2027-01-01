#!/usr/bin/env bash
set -e

cd "$(dirname "$0")"

MSG="${1:-Update website ($(date '+%Y-%m-%d %H:%M'))}"

git status -s

if [ -n "$(git status --porcelain)" ]; then
  git add -A
  git commit -m "$MSG"
  git push origin master
  echo "Deployed to GitHub Pages! Check Actions or https://nasehmajidi.github.io/"
else
  echo "No changes to commit."
fi