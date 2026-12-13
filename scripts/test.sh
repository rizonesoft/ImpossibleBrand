#!/usr/bin/env bash
# Keep slow process fixtures in separate pytest invocations. A failed batch fails the run.
set -eu
# A full suite must execute every batch even from a discovery-only shell.
unset PYTEST_ADDOPTS
cd "$(dirname "$0")/.."
if [[ ${1:-} == --queued ]]; then
    shift
    if command -v bosun >/dev/null 2>&1; then
        exec bosun run -- bash scripts/test.sh "$@"
    fi
fi
case "${1:-all}" in
    all|brand|review|runner|other) ;;
    *) echo "usage: bash scripts/test.sh [all|brand|review|runner|other]" >&2; exit 2 ;;
esac
review=() runner=() other=()
for file in scripts/tests/test_*.py; do
    case "${file##*/}" in
        test_review_*|test_three_pass.py) review+=("$file") ;;
        test_run.py|test_unattended.py|test_preflight.py) runner+=("$file") ;;
        *) other+=("$file") ;;
    esac
done
batch() {
    if [[ $selected == all || $selected == "$1" ]]; then
        echo "Testing $1"
        shift
        python3 -m pytest -q "$@"
    fi
}
selected=${1:-all}
batch brand tests
batch review "${review[@]}"
batch runner "${runner[@]}"
batch other "${other[@]}"
