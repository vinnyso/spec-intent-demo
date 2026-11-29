import json
import sys
import unittest
from pathlib import Path

from test_orders import CancellationTests


def main():
    path = Path(__file__).parent / "specs" / "order-cancellation.json"
    spec = json.loads(path.read_text())
    expected = {
        f"{spec['feature']}/{spec['requirement']}/{key}" for key in spec["criteria"]
    }
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(CancellationTests)
    linked = set()
    for test in suite:
        method = getattr(test, test._testMethodName)
        reference = getattr(method, "criterion", None)
        if reference:
            linked.add(reference)
            print(f"{reference} -> {test.id()}", flush=True)

    if not expected or expected != linked:
        print("Missing test links:", sorted(expected - linked))
        print("Unknown criteria:", sorted(linked - expected))
        return 1

    result = unittest.TextTestRunner(verbosity=2).run(suite)
    return int(not result.wasSuccessful() or bool(result.skipped or result.expectedFailures))


if __name__ == "__main__":
    sys.exit(main())
