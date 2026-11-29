# Can a customer cancel an order after it ships?

A small companion repo for “How do we know the code did what the spec asked?”
Run from the repository root with Python 3.8+ and its standard library.

    python3 verify.py

The check loads the reviewed criteria from specs/order-cancellation.json, matches
their feature/requirement/criterion IDs to the test annotations in test_orders.py,
prints the mapping, and runs the tests. GitHub Actions runs the same command for
pull requests and pushes.

## Reproduce a behavior failure

In orders.py, remove these two lines from Order.cancel and rerun the command:

    if self.status == "shipped":
        raise AlreadyShipped("Order has already shipped")

Both links still resolve. The unshipped-order test passes. The shipped-order test
fails because cancellation now succeeds. The mapping identifies AC-2.

## Reproduce a trace failure

Start from the original files. Remove the @covers line above the shipped-order
test, leaving the test itself intact. Run python3 -m unittest -v: both tests pass.
Run python3 verify.py: it exits with a missing link to order-cancellation/FR-017/AC-2.

## Scope

The JSON spec is the source of the expected criteria. A person reviews whether
they capture the intent and whether the assertions exercise each outcome.
An annotation alone cannot prove either. This example deliberately keeps one
feature and one test class so readers can inspect the whole check in one sitting.
