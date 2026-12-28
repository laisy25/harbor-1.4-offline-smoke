#!/bin/bash
set -u
cd /tests || exit 1
if python -m unittest -v test_outputs; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi
