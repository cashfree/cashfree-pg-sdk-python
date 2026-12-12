import unittest

from pydantic import ValidationError

from cashfree_pg.models.create_order_request import CreateOrderRequest
from cashfree_pg.models.customer_details import CustomerDetails
from cashfree_pg.models.order_entity import OrderEntity


class TestOrderCustomerPhone(unittest.TestCase):
    def test_phone_survives_order_serialization(self):
        for phone in ("0123456789", "+6591234567", "+3545551234", "+123456789012345"):
            with self.subTest(phone=phone):
                order = CreateOrderRequest.from_dict({
                    "order_amount": 10,
                    "order_currency": "INR",
                    "customer_details": {"customer_id": "example", "customer_phone": phone},
                })
                self.assertEqual(order.to_dict()["customer_details"]["customer_phone"], phone)
                response = OrderEntity.from_dict({"customer_details": {"customer_phone": phone}})
                self.assertEqual(response.customer_details.customer_phone, phone)

    def test_reject_invalid_phone(self):
        for phone in ("123456789", "12345678901", "+1234567890123456", "+65abcdefgh", 1234567890):
            with self.subTest(phone=phone), self.assertRaises(ValidationError):
                CustomerDetails(customer_id="example", customer_phone=phone)
