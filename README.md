# Laughing Carnival

A tiny Python project that generates playful carnival acts, taglines, and lineups.

This repository is intentionally complete enough to be useful for learning GitHub workflows:

- creating branches
- opening pull requests
- reviewing diffs
- filing issues
- running tests in CI
- editing docs and project metadata

## Features

- Generate a random carnival act
- Build a short themed lineup
- Export results as plain text or JSON
- Run without any third-party dependencies

## Quick Start

```bash
python -m venv .venv
. .venv/Scripts/activate
python -m pip install -e .
python -m laughing_carnival --lineup 3
```

Or run it without installation:

```bash
$env:PYTHONPATH="src"
python -m laughing_carnival --lineup 3
```

## Example

```bash
python -m laughing_carnival --theme moonlight --lineup 2 --format json
```

Example output:

```json
[
  {
    "name": "Professor Moonlight Popcorn",
    "role": "fortune juggler",
    "tagline": "Predicts applause before the juggling even starts."
  },
  {
    "name": "Captain Moonlight Whistle",
    "role": "confetti mechanic",
    "tagline": "Repairs the parade with exactly one dramatic bow."
  }
]
```

## Project Layout

```text
src/laughing_carnival/   Package source
tests/                   Unit tests
.github/                 CI and community files
```

## Development

Run tests:

```bash
python -m pip install -e .
python -m unittest discover -s tests -v
```

## Why This Repo Exists

The project theme is intentionally whimsical. The real goal is to give you a safe playground for practicing GitHub operations on a repository that feels realistic enough to be useful.
