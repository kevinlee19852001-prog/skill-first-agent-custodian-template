from skill_first_custodian.policy import ReviewOnlyPolicy


def test_review_only_invariants_are_immutable():
    assert ReviewOnlyPolicy.is_review_only() is True
    assert ReviewOnlyPolicy.execution_allowed() is False
    assert ReviewOnlyPolicy.side_effect_triggered() is False


def test_no_state_grants_execution():
    assert ReviewOnlyPolicy.execution_allowed() is False
