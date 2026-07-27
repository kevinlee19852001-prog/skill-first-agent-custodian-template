import unittest
"""Unit tests for module imports."""

import skill_first_custodian
import skill_first_custodian.loader
import skill_first_custodian.resolver
import skill_first_custodian.policy
import skill_first_custodian.validator


class _T(unittest.TestCase):
    def _t(self):
        test_imports_are_resolvable() -> None:
    self.assertTrue(skill_first_custodian.CapabilityRegistry
    self.assertTrue(skill_first_custodian.SkillFirstResolver
    self.assertTrue(skill_first_custodian.ReviewOnlyPolicy
