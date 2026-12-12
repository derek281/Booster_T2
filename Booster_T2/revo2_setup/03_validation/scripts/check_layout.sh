#!/usr/bin/env bash
set -euo pipefail
setup="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../.." && pwd)"
offline="$setup/02_offline"
python="$setup/03_validation/download_venv/bin/python"
"$setup/03_validation/download_venv/bin/pip" --version
for directory in debs/amd64 debs/arm64 wheels/amd64_py312 wheels/arm64_py312; do
    files=("$offline/$directory"/*)
    test -f "${files[0]}"
    printf '%s has %s files\n' "$directory" "${#files[@]}"
done
while read -r package revision; do
    test -d "$offline/source/$package"
    test "$(git -C "$setup/01_online/source/$package" rev-parse HEAD)" = "$revision"
done < "$offline/source-revisions.txt"
env -u PYTHONPATH "$python" -m pip --disable-pip-version-check install \
    --no-cache-dir --dry-run --ignore-installed --no-index --find-links "$offline/wheels/amd64_py312" \
    -r "$offline/requirements.txt"
