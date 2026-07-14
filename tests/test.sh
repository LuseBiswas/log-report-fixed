#!/bin/bash
# Verifier: run the pytest suite and record the reward for Harbor.
# pytest + pytest-json-ctrf are baked into the environment image; test.sh installs nothing.
# Do NOT use `set -e` here: we must capture pytest's exit code and always write
# the reward file on every code path.

mkdir -p /logs/verifier

pytest /tests/test_outputs.py -rA --ctrf /logs/verifier/ctrf.json
_EXIT_CODE=$?

if [ "$_EXIT_CODE" -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi

exit "$_EXIT_CODE"
