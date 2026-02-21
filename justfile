build:
  uv run main.py

compile:
  typst compile chef.typ

build-all: build compile
