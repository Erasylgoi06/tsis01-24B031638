"""Inventory availability checker: read-only, fictional quantities."""
import json
import sys


def validate(stock, requested):
    for value in (stock, requested):
        if type(value) not in (int, float):
            return False
        if not 0 <= value <= 1000 or value != int(value):
            return False
    return requested >= 1


def check(stock, requested):
    if not validate(stock, requested):
        return "INVALID: use whole units in range"
    if requested <= stock:
        return "AVAILABLE"
    return "UNAVAILABLE"


def main():
    try:
        stock, requested = json.loads(sys.argv[1])
    except (IndexError, ValueError, TypeError):
        print("INVALID: use whole units in range")
        return
    print(check(stock, requested))


if __name__ == "__main__":
    main()
