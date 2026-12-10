"""Offline synthetic tests: never contacts GitHub or executes repository code."""
import importlib.util
import pathlib
import unittest

HERE = pathlib.Path(__file__).resolve().parents[1]
MODULE_PATH = HERE / "01_GITHUB_READONLY" / "inventory.py"
spec = importlib.util.spec_from_file_location("elif_inventory", MODULE_PATH)
inventory = importlib.util.module_from_spec(spec)
spec.loader.exec_module(inventory)

class FakeFetcher:
    def __init__(self, missing=None, rate_limit=False):
        self.paths = []
        self.missing = missing
        self.rate_limit = rate_limit

    def __call__(self, path):
        self.paths.append(path)
        if len(self.paths) > 7:
            raise AssertionError("Unexpected request over ceiling")
        if self.rate_limit:
            raise inventory.InventoryError("Synthetic 403 quota")
        if path.startswith("users/"):
            result = [{"name": r, "default_branch": "main"} for r in inventory.REPOS]
            return [x for x in result if x["name"] != self.missing]
        return [{"number": 2, "draft": True,
                 "html_url": "https://github.com/example/pull/2"}]

class InventoryTests(unittest.TestCase):
    def test_six_repositories_seven_requests(self):
        fetch = FakeFetcher()
        data = inventory.build_inventory(fetch)
        self.assertEqual(len(fetch.paths), 7)
        self.assertEqual(len(data["repositories"]), 6)
        self.assertEqual(sum(x["open_pull_requests"] for x in data["repositories"]), 6)
        self.assertTrue(data["approval_required"])
        self.assertIsNone(data["live_agents_verified"])

    def test_missing_repo_refuses_partial_count(self):
        fetch = FakeFetcher(missing="ot-backend-v3")
        with self.assertRaises(inventory.InventoryError):
            inventory.build_inventory(fetch)
        self.assertEqual(len(fetch.paths), 1)

    def test_quota_does_not_retry(self):
        fetch = FakeFetcher(rate_limit=True)
        with self.assertRaises(inventory.InventoryError):
            inventory.build_inventory(fetch)
        self.assertEqual(len(fetch.paths), 1)

    def test_invalid_pr_list_refuses_partial_output(self):
        def fetch(path):
            if path.startswith("users/"):
                return [{"name": r, "default_branch": "main"} for r in inventory.REPOS]
            return [{}] * 100
        with self.assertRaises(inventory.InventoryError):
            inventory.build_inventory(fetch)

    def test_allowlist_denies_other_endpoints(self):
        client = inventory.PublicGitHubClient()
        with self.assertRaises(inventory.InventoryError):
            client("repos/OnlineElevatorCEO/ot-backend-v3/contents/.env")
        self.assertEqual(client.requests, 0)

if __name__ == "__main__":
    unittest.main()
