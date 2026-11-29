import unittest

from orders import AlreadyShipped, Order


def covers(reference):
    def annotate(test):
        test.criterion = reference
        return test
    return annotate


class CancellationTests(unittest.TestCase):
    @covers("order-cancellation/FR-017/AC-1")
    def test_unshipped_order_can_be_canceled(self):
        order = Order("unshipped")
        order.cancel()
        self.assertEqual(order.status, "canceled")

    @covers("order-cancellation/FR-017/AC-2")
    def test_shipped_order_stays_shipped(self):
        order = Order("shipped")
        with self.assertRaises(AlreadyShipped):
            order.cancel()
        self.assertEqual(order.status, "shipped")
