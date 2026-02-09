# cli-calculator-test

A small Python CLI calculator supporting `add`, `subtract`, `multiply`, and `divide`.

## Requirements

- Python 3.12+

## Install (editable / for development)

```bash
python -m pip install -U pip
python -m pip install -e ".[test]"
```

## Usage

Canonical syntax:

```bash
cli-calculator-test <operation> <a> <b>
```

Operations: `add | subtract | multiply | divide`

Examples:

```bash
cli-calculator-test add 1 2
cli-calculator-test subtract 5 3
cli-calculator-test multiply 2 4
cli-calculator-test divide 8 2
```

### Exit codes

- `0`: success
- `1`: domain/operation error (e.g. division by zero)
- `2`: usage/parsing error (from `argparse`)

### Error behavior

- Success: prints only the result to `stdout`.
- Domain error (e.g. `divide 1 0`): prints a short message to `stderr` and exits with code `1`.

## Run tests

```bash
pytest
```

## Run without installing the console script

```bash
python -m cli_calculator_test.cli add 1 2
```
