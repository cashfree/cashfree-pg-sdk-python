import json
import unittest
from types import SimpleNamespace

from pydantic import ValidationError

from cashfree_pg.api_client import ApiClient
from cashfree_pg.models.recon_entity_data_inner import ReconEntityDataInner
from cashfree_pg.models.recon_entity_data_inner_dispute_details import ReconEntityDataInnerDisputeDetails


class TestReconDisputeDetails(unittest.TestCase):
    def test_deserialize_mixed_recon_page(self):
        dispute = {"dispute_note": "under review"}
        rows = [{"dispute_details": value} for value in ([], dispute, {}, None)] + [{}]
        response = SimpleNamespace(data=json.dumps({"data": rows}).encode())
        with ApiClient() as client:
            page = client.deserialize(response, "ReconEntity")

        empty, populated, blank, null, missing = page.data
        self.assertEqual(empty.dispute_details, [])
        self.assertIsInstance(populated.dispute_details, ReconEntityDataInnerDisputeDetails)
        self.assertEqual(populated.dispute_details.dispute_note, "under review")
        self.assertIsInstance(blank.dispute_details, ReconEntityDataInnerDisputeDetails)
        self.assertIsNone(null.dispute_details)
        self.assertIsNone(missing.dispute_details)
        self.assertEqual(page.to_dict()["data"], rows[:3] + [{}, {}])

    def test_reject_invalid_dispute_details(self):
        for value in ([{"dispute_note": "unexpected list"}], "invalid", {"dispute_note": 123}):
            with self.subTest(value=value), self.assertRaises(ValidationError):
                ReconEntityDataInner.from_dict({"dispute_details": value})
