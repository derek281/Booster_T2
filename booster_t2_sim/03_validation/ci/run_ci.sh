#!/usr/bin/env bash

set -e
set -o pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"

cd "$PROJECT_ROOT"

PROFILE="${1:-full}"

case "$PROFILE" in
    quick|full|offline)
        ;;
    *)
        echo "Usage: $0 {quick|full|offline}"
        exit 2
        ;;
esac

# Prevent overlapping CI runs.
if [[ "${2:-}" != "--isolated" ]]; then

    mkdir -p "$SCRIPT_DIR/reports"

    exec 9>"$SCRIPT_DIR/reports/ci.lock"

    if ! flock -n 9; then
        echo "[FAIL] Another CI run is active"
        exit 1
    fi

fi

# Isolate the entire offline CI workflow.
if [[ "$PROFILE" == "offline" ]]; then

    if [[ "${2:-}" != "--isolated" ]]; then

        export CI_PARENT_NETNS
        CI_PARENT_NETNS="$(readlink /proc/self/ns/net)"

        exec unshare \
            --user \
            --map-root-user \
            --net \
            --ipc \
            bash "$SCRIPT_DIR/run_ci.sh" \
            offline --isolated

    fi

    ip link set lo up

    unset http_proxy https_proxy all_proxy
    unset HTTP_PROXY HTTPS_PROXY ALL_PROXY
    unset no_proxy NO_PROXY

    echo "===== NETWORK ISOLATION ====="

    CURRENT_NETNS="$(readlink /proc/self/ns/net)"

    echo "Parent namespace: ${CI_PARENT_NETNS:-unknown}"
    echo "Current namespace: $CURRENT_NETNS"

    test -n "${CI_PARENT_NETNS:-}"
    test "$CURRENT_NETNS" != "$CI_PARENT_NETNS"

    ip -br addr
    ip route show
    ip -6 route show

    python3 -c '
import socket

interfaces = {
    name for _, name in socket.if_nameindex()
}

assert interfaces == {"lo"}, interfaces
print("[PASS] Loopback-only network")
'

    test -z "$(ip route show)"
    test -z "$(ip -6 route show default)"

    export CI_NETWORK_ISOLATED=1

    echo "[PASS] Strict network isolation"

else

    unset CI_NETWORK_ISOLATED

fi

export PYTEST_DISABLE_PLUGIN_AUTOLOAD=1
export PADDLE_PDX_DISABLE_MODEL_SOURCE_CHECK=True
export PYTHONUNBUFFERED=1

exec python3 -u \
    "$SCRIPT_DIR/ci_runner.py" \
    "$PROFILE"
