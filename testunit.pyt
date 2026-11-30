import unittest
from assim10 import Verify_email

class TestEmailValidator(unittest.TestCase):
    def test_accepts_well_formed_address(self):
        self.assertTrue(Verify_email("patient@example.com"))

    def test_rejects_missing_at_sign(self):
        self.assertFalse(Verify_email("patientexample.com"))

    def test_rejects_none_or_empty(self):
        self.assertFalse(Verify_email(None))
        self.assertFalse(Verify_email(""))

    def test_rejects_multiple_at_signs(self):
        self.assertFalse(Verify_email("a@b@example.com"))

    def test_rejects_missing_local_or_domain(self):
        self.assertFalse(Verify_email("@example.com"))
        self.assertFalse(Verify_email("patient@"))

    def test_rejects_domain_without_dot(self):
        self.assertFalse(Verify_email("patient@localhost"))

    def test_rejects_whitespace(self):
        self.assertFalse(Verify_email("pa tient@example.com"))

    # Added after refactoring (characterization / specification tests)
    def test_rejects_underscore_in_domain(self):
        self.assertFalse(Verify_email("user@exa_mple.com"))

    def test_rejects_non_string_input(self):
        self.assertFalse(Verify_email(123))

if __name__ == "__main__":
    unittest.main()