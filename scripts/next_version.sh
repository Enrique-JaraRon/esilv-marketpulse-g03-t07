#!/usr/bin/env bash
set -euo pipefail

last_tag() {
    git describe --tags --abbrev=0 --match 'v[0-9]*.[0-9]*.[0-9]*' HEAD 2>/dev/null || true
}

commits_since() {
    if [[ -n "$1" ]]; then
        git log "$1..HEAD" --format='%s%n%b'
    else
        git log --format='%s%n%b'
    fi
}

bump_type() {
    local messages
    messages=$(cat)

    if grep -qE '^[a-z]+(\([^)]*\))?!:|^BREAKING[ -]CHANGE:' <<< "$messages"; then
        echo major
    elif grep -qE '^feat(\([^)]*\))?:' <<< "$messages"; then
        echo minor
    elif grep -qE '^fix(\([^)]*\))?:' <<< "$messages"; then
        echo patch
    else
        echo none
    fi
}

next_version() {
    local major minor patch
    IFS=. read -r major minor patch <<< "${1#v}"

    case "$2" in
        major) echo "v$((major + 1)).0.0" ;;
        minor) echo "v$major.$((minor + 1)).0" ;;
        patch) echo "v$major.$minor.$((patch + 1))" ;;
    esac
}

main() {
    local last bump next
    last=$(last_tag)
    bump=$(commits_since "$last" | bump_type)

    if [[ "$bump" == none ]]; then
        echo "No version bump needed."
        return
    fi

    next=$(next_version "${last:-v0.0.0}" "$bump")
    echo "Next version: $next ($bump)"

    if [[ -n "${GITHUB_OUTPUT:-}" ]]; then
        printf 'next=%s\n' "$next" >> "$GITHUB_OUTPUT"
    fi
}

if [[ "${BASH_SOURCE[0]}" == "$0" ]]; then
    main "$@"
fi
