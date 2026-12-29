"""Compare expected asset types with a local read-back snapshot."""

import json, sys
from pathlib import Path


def missing(data):
    expected, actual = data["expected"], data["present"]
    if not all(
        isinstance(a, list) and all(isinstance(k, str) for k in a)
        for a in (expected, actual)
    ):
        raise ValueError()
    allowed = {"channel", "folder", "project", "welcome"}
    if not expected or not set(expected + actual) <= allowed:
        raise ValueError()
    return sorted(set(expected) - set(actual))


if __name__ == "__main__":
    try:
        result = missing(json.loads(Path(sys.argv[1]).read_text("utf-8-sig")))
    except (ValueError, OSError, IndexError, KeyError, TypeError):
        print("Check the JSON snapshot.")
        sys.exit(2)
    print(json.dumps({"missing": result}))
    sys.exit(int(bool(result)))
