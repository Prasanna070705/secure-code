#!/bin/sh
# Regenerate the build log and static-analysis report used as CS4 inputs.
set -e
cd "$(dirname "$0")/.."
make -C data/ecu_src clean >/dev/null
make -C data/ecu_src build 2> data/logs/build.log >/dev/null || true
cppcheck --addon=misra --xml --enable=all --suppress=missingIncludeSystem data/ecu_src 2> data/logs/cppcheck.xml >/dev/null || true
make -C data/ecu_src clean >/dev/null
echo "logs written to data/logs/"
