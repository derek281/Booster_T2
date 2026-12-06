#!/usr/bin/env bash

BOOSTER_ROOT="$HOME/robot_project/booster_t2"
OFFLINE_ROOT="$HOME/robot_project/offline packages"

FAIL=0

check_cmd()
{
    CMD="$1"

    if command -v "$CMD" >/dev/null 2>&1; then
        echo "[PASS] $CMD"
    else
        echo "[FAIL] $CMD"
        FAIL=1
    fi
}

echo "============================================="
echo " BOOSTER T2 ENVIRONMENT CHECK"
echo "============================================="

echo
echo "--- OS ---"
grep '^PRETTY_NAME=' /etc/os-release
echo "Architecture: $(uname -m)"

echo
echo "--- Directories ---"

if [ -d "$BOOSTER_ROOT" ]; then
    echo "[PASS] Booster workspace"
else
    echo "[FAIL] Booster workspace"
    FAIL=1
fi

if [ -d "$OFFLINE_ROOT" ]; then
    echo "[PASS] Offline package repository"
else
    echo "[FAIL] Offline package repository"
    FAIL=1
fi

echo
echo "--- Toolchain ---"

check_cmd gcc
check_cmd g++
check_cmd make
check_cmd cmake
check_cmd git
check_cmd python3
check_cmd pip3
check_cmd pkg-config

echo
echo "--- Versions ---"

gcc --version 2>/dev/null | head -n 1
g++ --version 2>/dev/null | head -n 1
cmake --version 2>/dev/null | head -n 1
python3 --version 2>/dev/null
git --version 2>/dev/null

echo
echo "============================================="

if [ "$FAIL" -eq 0 ]; then
    echo "SECTION 01 RESULT: PASS"
else
    echo "SECTION 01 RESULT: FAIL"
fi

echo "============================================="

exit "$FAIL"
