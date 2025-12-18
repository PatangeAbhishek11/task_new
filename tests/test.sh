#!/bin/bash
set -e

python /tests/test_output.py

echo 1 > /logs/verifier/reward.txt
