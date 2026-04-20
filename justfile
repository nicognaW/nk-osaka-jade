build:
    python3 scripts/build.py

validate:
    python3 scripts/validate_palette.py

watch:
    watchexec -w palette.json -w templates -- just build

clean:
    rm -rf dist
