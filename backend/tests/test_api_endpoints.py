from pathlib import Path
import unittest

from scripts.api_endpoints import find_unmatched, parse_burp_api_paths, parse_openapi_paths


ROOT = Path(__file__).resolve().parents[2]
OPENAPI = ROOT / "backend" / "openapi" / "openapi.yaml"


class TestApiEndpoints(unittest.TestCase):
    def test_all_burp_endpoints_are_covered_by_openapi(self) -> None:
        burp_path = ROOT / "data" / "captured_traffic" / "temple_api"
        endpoints = parse_burp_api_paths(burp_path)
        openapi_paths = parse_openapi_paths(OPENAPI)
        self.assertTrue(endpoints, msg="Capture has no API paths.")
        unmatched = find_unmatched(endpoints, openapi_paths)
        self.assertEqual(
            unmatched,
            [],
            msg=f"Unmatched endpoints in burp capture: {unmatched}",
        )

    def test_openapi_has_paths(self) -> None:
        openapi_paths = parse_openapi_paths(OPENAPI)
        self.assertTrue(openapi_paths, msg="openapi.yaml has no paths parsed.")


if __name__ == "__main__":
    unittest.main()
