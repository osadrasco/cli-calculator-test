# CLI Calculator

Python CLI calculator with four operations: `add`, `subtract`, `multiply`, `divide`.

## Requirements

- Python **3.12+**

## Setup

Create a virtualenv (optional) and install in editable mode:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
```

## Usage

Installed command:

```bash
cli-calculator add 1 2
cli-calculator subtract 5 3
cli-calculator multiply 2 4
cli-calculator divide 8 2
```

Module mode:

```bash
python -m cli_calculator add 1 2
```

### Exit codes and errors

- `0`: success
- `1`: runtime error (e.g. division by zero)
- `2`: invalid usage / parsing error (argparse)

Example:

```bash
cli-calculator divide 1 0
# stderr: division by zero
# exit code: 1
```

## Tests

```bash
pip install -e .
pip install pytest
pytest
```
