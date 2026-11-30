#!/bin/bash
cd "$(dirname "$0")"
L=/tmp/claude-0/-home-user-unogamer03/dfbb546d-a10e-5bfb-8808-a280eafcfc10/scratchpad/run2.log
until grep -q "done interior" $L; do sleep 10; done
SAMPLES=160 ./runall.sh packaging merch stationery
