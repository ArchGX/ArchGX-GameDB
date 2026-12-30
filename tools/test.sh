#!/bin/sh
# Check the checker: the good sample passes, every bad one fails.
cd "$(dirname "$0")" || exit 1
python3 check.py samples/good.csv || { echo "good.csv was refused"; exit 1; }
for f in samples/bad-*.csv; do
	if python3 check.py "$f"; then echo "$f was accepted"; exit 1; fi
done
echo "checker OK"
