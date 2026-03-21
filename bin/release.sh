#!/bin/bash
# usage: ./release.sh 0.1.0

set -e

VERSION=$1

if [ -z "$VERSION" ]; then
    echo "Usage: ./release.sh <version>"
    exit 1
fi

sed -i '' "s/^version = .*/version = \"$VERSION\"/" pyproject.toml
git add pyproject.toml
git commit -m "Release v$VERSION"
git tag "v$VERSION"
git push origin main
git push origin "v$VERSION"
