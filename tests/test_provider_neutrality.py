from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent


def test_repo_contains_no_provider_affiliation_claims():
    readme = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
    expected = "This project is a provider-neutral reference template and is not an official component of any agent runtime or AI provider."
    assert expected in readme, "README must contain provider-neutrality statement"


def test_no_provider_names_in_public_top_level():
    provider_tokens = ("Hermes", "OpenAI", "Anthropic", "Google", "Microsoft")
    readme = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
    for token in provider_tokens:
        assert token not in readme, f"public README must not contain provider token: {token}"


def test_no_private_project_identifiers():
    private_id_tokens = tuple(f"K{number}" for number in (29, 17, 20, 22, 28))
    for path in REPO_ROOT.rglob("*"):
        relative = path.relative_to(REPO_ROOT)
        if path.is_dir() or any(
            part in {".git", "__pycache__", ".publication_reports"}
            for part in relative.parts
        ):
            continue
        text = path.read_bytes()
        for token in private_id_tokens:
            if token.encode("ascii") in text:
                raise AssertionError(f"private project identifier found in public file {path}: {token}")
