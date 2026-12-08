"""Inventory availability checker: read-only, fictional quantities."""
import json
import sys

INVALID = "INVALID: use whole units in range"


def validate(stock, requested):
    for value in (stock, requested):
        if type(value) not in (int, float):
            return False
        if not 0 <= value <= 1000 or value != int(value):
            return False
    return requested >= 1


def check(stock, requested):
    if not validate(stock, requested):
        return INVALID
    return "AVAILABLE" if requested <= stock else "UNAVAILABLE"


def parse_args(args):
    if len(args) != 1:
        raise ValueError("expected exactly one JSON array")
    values = json.loads(args[0])
    if not isinstance(values, list) or len(values) != 2:
        raise ValueError("expected two array elements")
    return values


def main(args=None):
    try:
        stock, requested = parse_args(sys.argv[1:] if args is None else args)
        result = check(stock, requested)
    except (ValueError, TypeError, RecursionError):
        result = INVALID
    print(result)
    return 2 if result == INVALID else 0


if __name__ == "__main__":
    sys.exit(main())
