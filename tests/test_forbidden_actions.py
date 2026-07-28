from pathlib import Path
from skill_first_custodian.policy import DEFAULT_FORBIDDEN_ACTIONS, ForbiddenActionPolicy


DIRNAME = Path(__file__).resolve().parent
README = DIRNAME.parent / "README.md"


def test_default_forbidden_actions_preserved():
    policy = ForbiddenActionPolicy()
    for action in DEFAULT_FORBIDDEN_ACTIONS:
        assert policy.is_forbidden(action)


def test_provider_claims_fail_publication():
    readme = README.read_text(encoding="utf-8")
    prohibited = ["official Hermes", "Hermes component", "built for Hermes", "Hermes-only"]
    for token in prohibited:
        assert token not in readme, f"prohibited provider claim found: {token}"
