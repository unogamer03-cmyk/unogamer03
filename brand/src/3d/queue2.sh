#!/bin/bash
cd "$(dirname "$0")"
L=/tmp/claude-0/-home-user-unogamer03/dfbb546d-a10e-5bfb-8808-a280eafcfc10/scratchpad/run1.log
until grep -q "done merch" $L; do sleep 10; done
SAMPLES=160 ./runall.sh stationery devices
SAMPLES=320 ./runall.sh billboard facade interior
