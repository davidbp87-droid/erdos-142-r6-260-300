#!/bin/sh
set -e
python3 verify.py witness_260.json witness_300.json
python3 alt_verify.py witness_260.json witness_300.json
