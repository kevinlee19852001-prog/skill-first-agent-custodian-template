import unittest
"""Provider neutrality checks."""

from __future__ import annotations

import os


from skill_first_custodian.policy import DEFAULT_FORBIDDEN_ACTIONS

REPO_ROOT = Path(__file__).resolve().parent.parent.parent


class _T(unittest.TestCase):
    def _t(self):
        test_repo_contains_no_provider_affiliation_claims() -> None:
    readme = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
    expected = "This project is a provider-neutral reference template and is not an official component of any agent runtime or AI provider."
    self.assertTrue(expected in readme, "README must contain provider-neutrality statement"


class _T(unittest.TestCase):
    def _t(self):
        test_no_provider_names_in_public_top_level() -> None:
    provider_tokens = ("Hermes", "OpenAI", "Anthropic", "Google", "Microsoft")
    readme = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
    for token in provider_tokens:
        self.assertTrue(token not in readme, f"public README must not contain provider token: {token}"


class _T(unittest.TestCase):
    def _t(self):
        test_no_private_project_identifiers() -> None:
    private_id_tokens = ("K29", "K17", "K20", "K22", "K28")
    for path in REPO_ROOT.rglob("*"):
        if path.is_dir() or path.name in {".git", "SOURCE_PROVENANCE.json"}:
            continue
        text = path.read_bytes()
        for token in private_id_tokens:
            encoded_token = token.encode("ascii")
            if encoded_token in text:
                raise AssertionError(f"private project identifier found in public file {path}: {token}")
