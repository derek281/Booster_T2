#!/usr/bin/env bash

SDK="$HOME/robot_project/booster_t2/sdk/booster_robotics_sdk"

FILE="$SDK/include/booster/robot/b1/b1_loco_client.hpp"

echo "============================================================"
echo " SECTION 20 EXACT WRAPPER SIGNATURES"
echo "============================================================"

grep -nE \
'int32_t[[:space:]]+(WaveHand|Handshake|HandOnChestGreeting|WholeBodyDance)' \
"$FILE" \
|| true

echo
echo "Context:"

grep -nE \
'HandOnChestGreeting|WholeBodyDance' \
"$FILE" \
| cut -d: -f1 \
| sort -nu \
| while read -r LINE
do
    START=$((LINE - 12))
    END=$((LINE + 25))

    if [ "$START" -lt 1 ]; then
        START=1
    fi

    echo
    echo "------------------------------------------------------------"
    sed -n "${START},${END}p" "$FILE"
done
