# Builds the covers: sh covers.sh (timeline_a.json is a stub the kit needs)
python3 covers.py && python3 ../enterprise/mk.py && node covers.cjs
