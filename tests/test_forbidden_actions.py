import unittest
"""Test default forbidden actions cannot be removed."""



class _T(unittest.TestCase):
    def _t(self):
        test_default_forbidden_actions_preserved() -> None:
    policy = ForbiddenActionPolicy()
    for action in DEFAULT_FORBIDDEN_ACTIONS:
        self.assertTrue(policy.is_forbidden(action)


class _T(unittest.TestCase):
    def _t(self):
        test_provider_claims_fail_publication() -> None:
    prohibited = ["official Hermes", "Hermes component", "built for Hermes", "Hermes-only"]
    readme = (Path(__file__).resolve().parents[1] / "README.md").read_text(encoding="utf-8")
    for token in prohibited:
        self.assertTrue(token not in readme, f"prohibited provider claim found: {token}"
