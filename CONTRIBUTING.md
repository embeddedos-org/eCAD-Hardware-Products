# Contributing to eCAD-Hardware-Products

Thank you for your interest in contributing!

## Getting Started

1. Fork the repository
2. Create a feature branch: `git checkout -b feat/my-feature`
3. Make your changes
4. Run the tests locally (`python3 run_all_tests.py`)
5. Submit a pull request

## Development Setup

Requires Python 3.10 or newer (CI tests 3.10, 3.11 and 3.12).

```bash
git clone https://github.com/embeddedos-org/eCAD-Hardware-Products.git
cd eCAD-Hardware-Products
python3 -m pip install -r tools/requirements.txt
python3 -m pip install pytest
python3 run_all_tests.py          # runs pytest over tests/
```

Optional tools (ngspice, Icarus Verilog, KiCad `kicad-cli`, OpenSCAD and
`tools/requirements-cad.txt`) turn more checks on; without them the related
tests skip. See [README.md](README.md#install-tooling-and-run-the-tests) and
`tools/requirements.txt`.

## Code Guidelines

- **Language:** Python 3.10+ for the tooling in `tools/` and the tests in `tests/`
- **Lint:** CI runs `ruff check . --select=E,F,W --ignore=E501` and
  `mypy . --ignore-missing-imports --no-strict-optional` (both currently non-blocking)
- **Naming:** `snake_case` for functions, variables and modules
- **Tests:** see [TESTING.md](TESTING.md)

## Commit Messages

Follow [Conventional Commits](https://www.conventionalcommits.org/):
```
feat: add new feature
fix: resolve bug
docs: update documentation
```

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

### Exception: the EmbeddedOS original boards

The EmbeddedOS original boards in `boards/eos/` are Copyright (c) 2026 Kartikeydheer Srivastava, all rights
reserved. They are not under the MIT License, and the paragraph above does not apply to them.
The exact files are listed in [boards/eos/README.md](boards/eos/README.md#licence).

A change to those files is accepted only if its author agrees that Kartikeydheer Srivastava
may use and relicense the change on any terms. Say so in the pull request.
