"""Offline coverage for the Level 0 park lookup. No API key or network needed."""

import unittest
from unittest.mock import patch

import requests

from levels import nps_client


@patch.dict("os.environ", {"NPS_API_KEY": "test-only"})
@patch.object(nps_client.requests, "get")
class ParkLookupTests(unittest.TestCase):
    def test_park_record_is_preserved(self, get):
        park = {"parkCode": "yell", "fullName": "Yellowstone"}
        get.return_value.json.return_value = {"data": [park]}
        self.assertEqual(nps_client.fetch_park("yell"), park)
        get.assert_called_once_with(
            f"{nps_client.NPS_BASE_URL}/parks",
            params={"parkCode": "yell", "limit": 1},
            headers={"X-Api-Key": "test-only"},
            timeout=20,
        )

    def test_no_results_gives_park_code_guidance(self, get):
        get.return_value.json.return_value = {"data": []}
        with self.assertRaisesRegex(RuntimeError, "No park found for park code 'none'"):
            nps_client.fetch_park("none")

    def test_malformed_payload_is_not_a_missing_park(self, get):
        for payload in (None, [], {}, {"data": None}, {"data": "oops"}, {"data": [None]}):
            with self.subTest(payload=payload):
                get.return_value.json.return_value = payload
                with self.assertRaisesRegex(RuntimeError, "Unexpected NPS response"):
                    nps_client.fetch_park("yell")

    def test_invalid_json_has_a_clear_error(self, get):
        error = ValueError("invalid document")
        get.return_value.json.side_effect = error
        with self.assertRaisesRegex(RuntimeError, "invalid JSON") as caught:
            nps_client.fetch_park("yell")
        self.assertIs(caught.exception.__cause__, error)

    def test_only_the_requested_first_park_is_consumed(self, get):
        park = {"parkCode": "yell"}
        get.return_value.json.return_value = {"data": [park, None]}
        self.assertEqual(nps_client.fetch_park("yell"), park)

    def test_http_error_precedes_payload_parsing(self, get):
        get.return_value.raise_for_status.side_effect = requests.HTTPError("429")
        with self.assertRaises(requests.HTTPError):
            nps_client.fetch_park("yell")
        get.return_value.json.assert_not_called()
