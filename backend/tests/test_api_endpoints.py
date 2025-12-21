from pathlib import Path
import unittest

from api_endpoints import find_unmatched, parse_burp_api_paths, parse_openapi_paths


class TestApiEndpoints(unittest.TestCase):
    def test_all_burp_endpoints_are_covered_by_openapi(self) -> None:
        burp_path = Path("captured_traffic/temple_api")
        openapi_path = Path("openapi.yaml")
        endpoints = parse_burp_api_paths(burp_path)
        openapi_paths = parse_openapi_paths(openapi_path)
        unmatched = find_unmatched(endpoints, openapi_paths)
        self.assertEqual(
            unmatched,
            [],
            msg=f"Unmatched endpoints in burp capture: {unmatched}",
        )

    def test_openapi_has_paths(self) -> None:
        openapi_path = Path("openapi.yaml")
        openapi_paths = parse_openapi_paths(openapi_path)
        self.assertTrue(openapi_paths, msg="openapi.yaml has no paths parsed.")


if __name__ == "__main__":
    unittest.main()
