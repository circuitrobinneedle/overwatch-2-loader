#!/bin/sh
set -eu
python -m venv .venv
. .venv/bin/activate
pip install -e .
echo installed overwatch-2-loader
# qnf4-ea2c
