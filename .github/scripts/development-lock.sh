#!/usr/bin/env bash
# A remote Git ref is the shared lock across separate cloud checkouts.
set -euo pipefail

ref=refs/heads/automation/development-lock
remote=${KAZUMI_DEVELOPMENT_REMOTE:-origin}
git_remote() {
  git -c 'credential.helper=!gh auth git-credential' "$@"
}

read_lock() {
  local result
  result=$(git_remote ls-remote --refs "$remote" "$ref") || return 1
  printf '%s' "${result%%$'\t'*}"
}

case ${1:-} in
  acquire)
    current=$(read_lock) || exit 1
    if [[ -n $current ]]; then
      printf 'Another development run holds %s\n' "$current" >&2
      exit 75
    fi
    nonce=$(od -An -N16 -tx1 /dev/urandom | tr -d ' \n')
    token=$(printf 'Automated development lock %s [skip netlify]\n' "$nonce" |
      git -c user.name='Kazumi Development' -c user.email='codex@users.noreply.github.com' \
        commit-tree HEAD^{tree} -p HEAD)
    if git_remote push "--force-with-lease=$ref:" "$remote" "$token:$ref" >&2; then
      printf '%s\n' "$token"
    else
      current=$(read_lock) || exit 1
      if [[ $current == "$token" ]]; then
        printf '%s\n' "$token"
      elif [[ -n $current ]]; then
        exit 75
      else
        exit 1
      fi
    fi
    ;;
  check|release)
    token=${2:-}
    [[ $token =~ ^[0-9a-f]{40}$ ]] || exit 2
    current=$(read_lock) || exit 1
    if [[ $current != "$token" ]]; then
      printf 'Development lock ownership was lost.\n' >&2
      exit 75
    fi
    if [[ $1 == release ]]; then
      git_remote push "--force-with-lease=$ref:$token" "$remote" ":$ref"
    fi
    ;;
  *)
    printf 'Usage: %s acquire | check TOKEN | release TOKEN\n' "$0" >&2
    exit 2
    ;;
esac
