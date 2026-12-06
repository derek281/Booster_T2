#!/usr/bin/env bash

set -o pipefail

# ==================================================
# Booster T2 Perception Package Verification
# Section 03.04.06.01
# ==================================================

# 01. Resolve project directories.

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

PROJECT_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"

WORKSPACE="$PROJECT_ROOT/perception_ws"

PACKAGE_DIR="$WORKSPACE/src/booster_t2_perception"

MODULE_DIR="$PACKAGE_DIR/booster_t2_perception"

PACKAGE_NAME="booster_t2_perception"

# 02. Initialize verification counters.

PASS_COUNT=0
FAIL_COUNT=0

# 03. Define verification functions.

pass() {
    echo "[PASS] $1"
    PASS_COUNT=$((PASS_COUNT + 1))
}

fail() {
    echo "[FAIL] $1"
    FAIL_COUNT=$((FAIL_COUNT + 1))
}

check_file() {

    local file="$1"

    if [[ -f "$file" ]]; then
        pass "$file"
    else
        fail "Missing file: $file"
    fi
}

check_directory() {

    local directory="$1"

    if [[ -d "$directory" ]]; then
        pass "$directory"
    else
        fail "Missing directory: $directory"
    fi
}

# 04. Display project information.

echo
echo "=========================================="
echo " BOOSTER T2 PACKAGE VERIFICATION"
echo "=========================================="

echo "Project: $PROJECT_ROOT"
echo "Workspace: $WORKSPACE"
echo "Package: $PACKAGE_NAME"

# 05. Verify ROS 2 environment.

echo
echo "===== 01. ROS 2 ENVIRONMENT ====="

if [[ -f /opt/ros/humble/setup.bash ]]; then

    source /opt/ros/humble/setup.bash

    pass "ROS 2 Humble environment"

else

    fail "ROS 2 Humble environment missing"

fi

if [[ -f "$WORKSPACE/install/setup.bash" ]]; then

    source "$WORKSPACE/install/setup.bash"

    pass "Workspace environment"

else

    fail "Workspace installation missing"

fi

echo "ROS_DISTRO: ${ROS_DISTRO:-unknown}"

python3 --version

# 06. Verify package directories.

echo
echo "===== 02. PACKAGE DIRECTORIES ====="

check_directory "$WORKSPACE"

check_directory "$PACKAGE_DIR"

check_directory "$MODULE_DIR"

check_directory "$PACKAGE_DIR/config"

check_directory "$PACKAGE_DIR/launch"

check_directory "$PACKAGE_DIR/resource"

# 07. Verify Python modules.

echo
echo "===== 03. PYTHON SOURCE FILES ====="

for filename in \
    __init__.py \
    fake_camera_node.py \
    extended_camera_node.py \
    opencv_perception_node.py \
    ocr_engine.py \
    ocr_node.py \
    ocr_visualizer.py
do

    check_file "$MODULE_DIR/$filename"

done

# 08. Verify configuration files.

echo
echo "===== 04. CONFIGURATION FILES ====="

check_file "$PACKAGE_DIR/config/camera.yaml"

check_file "$PACKAGE_DIR/config/ocr.yaml"

check_file "$PACKAGE_DIR/launch/ocr_perception.launch.py"

# 09. Verify package metadata.

echo
echo "===== 05. PACKAGE METADATA ====="

check_file "$PACKAGE_DIR/package.xml"

check_file "$PACKAGE_DIR/setup.py"

check_file "$PACKAGE_DIR/setup.cfg"

check_file "$PACKAGE_DIR/resource/$PACKAGE_NAME"

# 10. Verify Python syntax.

echo
echo "===== 06. PYTHON SYNTAX ====="

for file in \
    "$MODULE_DIR"/*.py \
    "$PACKAGE_DIR/setup.py" \
    "$PACKAGE_DIR/launch/ocr_perception.launch.py"
do

    if python3 -m py_compile "$file"; then

        pass "Python syntax: $(basename "$file")"

    else

        fail "Python syntax: $file"

    fi

done

# 11. Verify installed ROS 2 package.

echo
echo "===== 07. INSTALLED PACKAGE ====="

if PACKAGE_SHARE="$(ros2 pkg prefix --share "$PACKAGE_NAME" 2>&1)"; then

    pass "ROS 2 package discovered"

    echo "Package share: $PACKAGE_SHARE"

    check_file "$PACKAGE_SHARE/package.xml"

    check_file "$PACKAGE_SHARE/config/camera.yaml"

    check_file "$PACKAGE_SHARE/config/ocr.yaml"

    check_file "$PACKAGE_SHARE/launch/ocr_perception.launch.py"

else

    fail "ROS 2 package discovery"

    echo "$PACKAGE_SHARE"

fi

# 12. Verify registered executables.

echo
echo "===== 08. REGISTERED EXECUTABLES ====="

if EXECUTABLES="$(ros2 pkg executables "$PACKAGE_NAME" 2>&1)"; then

    echo "$EXECUTABLES"

    for executable in \
        fake_camera_node \
        extended_camera_node \
        opencv_perception_node \
        ocr_node
    do

        if echo "$EXECUTABLES" | grep -Fxq "$PACKAGE_NAME $executable"; then

            pass "Executable: $executable"

        else

            fail "Executable missing: $executable"

        fi

    done

else

    fail "Cannot list package executables"

    echo "$EXECUTABLES"

fi

# 13. Verify launch arguments.

echo
echo "===== 09. LAUNCH CONFIGURATION ====="

if ros2 launch "$PACKAGE_NAME" \
    ocr_perception.launch.py \
    --show-args
then

    pass "Launch configuration available"

else

    fail "Launch configuration unavailable"

fi

# 14. Verify test fixture.

echo
echo "===== 10. TEST FIXTURE ====="

check_file \
    "$WORKSPACE/fixtures/images/ocr/ocr_02_bilingual.jpg"

# BEGIN UNIFIED YOLO STATIC VERIFICATION

echo
echo "===== 11. YOLO SOURCE FILES ====="

check_file "$MODULE_DIR/yolo_engine.py"
check_file "$MODULE_DIR/yolo_node.py"

echo
echo "===== 12. YOLO CONFIGURATION AND LAUNCH FILES ====="

check_file "$PACKAGE_DIR/config/yolo.yaml"

check_file "$PACKAGE_DIR/launch/yolo_perception.launch.py"

check_file "$PACKAGE_DIR/launch/combined_perception.launch.py"

echo
echo "===== 13. YOLO LAUNCH SYNTAX ====="

for filename in \
    yolo_perception.launch.py \
    combined_perception.launch.py
do

    file="$PACKAGE_DIR/launch/$filename"

    if python3 -m py_compile "$file"; then
        pass "Python syntax: $filename"
    else
        fail "Python syntax: $filename"
    fi

done

echo
echo "===== 14. INSTALLED YOLO RESOURCES ====="

if YOLO_SHARE="$(ros2 pkg prefix --share "$PACKAGE_NAME")"; then

    check_file "$YOLO_SHARE/config/yolo.yaml"

    check_file "$YOLO_SHARE/launch/yolo_perception.launch.py"

    check_file "$YOLO_SHARE/launch/combined_perception.launch.py"

    for resource in \
        config/yolo.yaml \
        launch/yolo_perception.launch.py \
        launch/combined_perception.launch.py
    do

        if cmp -s \
            "$PACKAGE_DIR/$resource" \
            "$YOLO_SHARE/$resource"
        then
            pass "Installed resource matches: $resource"
        else
            fail "Installed resource differs: $resource"
        fi

    done

else

    fail "Cannot locate installed YOLO resources"

fi

echo
echo "===== 15. YOLO EXECUTABLE ====="

if YOLO_EXECUTABLES="$(ros2 pkg executables "$PACKAGE_NAME")"; then

    if grep -Fxq \
        "$PACKAGE_NAME yolo_node" \
        <<< "$YOLO_EXECUTABLES"
    then
        pass "Executable: yolo_node"
    else
        fail "Executable missing: yolo_node"
    fi

else

    fail "Cannot list YOLO executable"

fi

echo
echo "===== 16. YOLO LAUNCH ARGUMENTS ====="

for filename in \
    yolo_perception.launch.py \
    combined_perception.launch.py
do

    if ros2 launch "$PACKAGE_NAME" \
        "$filename" \
        --show-args
    then
        pass "Launch configuration: $filename"
    else
        fail "Launch configuration: $filename"
    fi

done

echo
echo "===== 17. YOLO TEST FIXTURES ====="

for filename in \
    yolo_01_office.jpg \
    yolo_02_bus.jpg \
    yolo_03_people.jpg \
    yolo_05_fasteners.jpg
do

    check_file \
        "$WORKSPACE/fixtures/images/yolo/$filename"

done

check_file \
    "$PROJECT_ROOT/03_validation/yolo/combined_fixtures/01_bilingual.jpg"

check_file \
    "$PROJECT_ROOT/03_validation/yolo/combined_fixtures/02_bus.jpg"

echo
echo "===== 18. PRODUCTION VALIDATION SCRIPTS ====="

check_file \
    "$PROJECT_ROOT/03_validation/yolo/verify_production_yolo.py"

check_file \
    "$PROJECT_ROOT/03_validation/yolo/inference_regression_worker.py"

# END UNIFIED YOLO STATIC VERIFICATION

# 15. Display final verification summary.

echo
echo "=========================================="
echo " VERIFICATION SUMMARY"
echo "=========================================="

echo "Passed: $PASS_COUNT"
echo "Failed: $FAIL_COUNT"

TOTAL_COUNT=$((PASS_COUNT + FAIL_COUNT))

echo "Total checks: $TOTAL_COUNT"

if [[ "$FAIL_COUNT" -eq 0 ]]; then

    echo
    echo "[PASS] STATIC PACKAGE VERIFICATION"

    exit 0

else

    echo
    echo "[FAIL] STATIC PACKAGE VERIFICATION"

    exit 1

fi
