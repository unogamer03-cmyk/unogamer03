#!/bin/bash
cd "$(dirname "$0")"
for s in "$@"; do SAMPLES=${SAMPLES:-160} blender -b -P s_$s.py > ../../renders/$s.log 2>&1; echo "done $s"; done
