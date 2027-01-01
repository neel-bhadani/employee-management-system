#!/usr/bin/env bash
# Run in a private Xvfb display. Capture only the actual xterm window.
set -eu
export GIT_PAGER=cat
out=docs/screenshots
mkdir -p "$out/git" "$out/testing"
capture() {
  xterm -geometry 125x52+0+0 -fa Monospace -fs 12 -bg '#101827' -fg white \
    -e bash -ec '
      file=$1
      shift
      for command in "$@"; do
        printf "$ %s\n" "$command"
        bash -ec "$command"
      done
      sleep 1
      import -window "$WINDOWID" "$file"
    ' bash "$out/$1.png" "${@:2}"
  test -s "$out/$1.png"
}
capture git/01-git-status 'git --version' 'git status'
capture git/02-git-branches 'git branch -a' 'git branch -a --merged origin/main'
capture git/03-git-commit-history 'git log --oneline'
capture git/04-git-merge-history 'git log --merges --oneline' 'git log --oneline --graph --decorate --all -18'
capture git/05-git-remote 'git remote -v'
capture testing/01-automated-tests 'python3 -m unittest discover -s tests -v'
capture testing/02-test-results 'node tests/query.cjs'
