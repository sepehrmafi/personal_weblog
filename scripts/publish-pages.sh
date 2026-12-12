#!/bin/sh
set -eu

root=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
cd "$root"
branch=gh-pages
publish_origin=$(git remote get-url origin)
checkout=$(mktemp -d)
trap 'rm -rf -- "$checkout"' EXIT

npm --prefix frontend run build:pages
.venv/bin/python backend/manage.py export_pages frontend/dist-pages "$@"

if git ls-remote --exit-code --heads "$publish_origin" "$branch" >/dev/null; then
    git clone --depth=1 --branch "$branch" "$publish_origin" "$checkout"
else
    status=$?
    [ "$status" -eq 2 ] || exit "$status"
    git -C "$checkout" init -b "$branch"
    git -C "$checkout" remote add origin "$publish_origin"
fi

rsync -a --delete --exclude=/.git/ --exclude=/CNAME frontend/dist-pages/ "$checkout/"
git -C "$checkout" add --all
if ! git -C "$checkout" diff --cached --quiet; then
    git -C "$checkout" commit -m "Publish website"
    git -C "$checkout" push origin "$branch"
fi
