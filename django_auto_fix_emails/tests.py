from django.test import SimpleTestCase

from .corrector import fix_email_domain, DOMAIN_CORRECTIONS


class FixEmailDomainTests(SimpleTestCase):
    """Tests for the fix_email_domain function."""

    def test_gmail_con(self):
        self.assertEqual(fix_email_domain('user@gmail.con'), 'user@gmail.com')

    def test_icloud_con(self):
        self.assertEqual(fix_email_domain('user@icloud.con'), 'user@icloud.com')

    def test_yahoo_con(self):
        self.assertEqual(fix_email_domain('user@yahoo.con'), 'user@yahoo.com')

    def test_hotmail_con(self):
        self.assertEqual(fix_email_domain('user@hotmail.con'), 'user@hotmail.com')

    def test_outlook_con(self):
        self.assertEqual(fix_email_domain('user@outlook.con'), 'user@outlook.com')

    def test_gamil_typo(self):
        self.assertEqual(fix_email_domain('user@gamil.com'), 'user@gmail.com')

    def test_hotmial_typo(self):
        self.assertEqual(fix_email_domain('user@hotmial.com'), 'user@hotmail.com')

    def test_gnail_typo(self):
        self.assertEqual(fix_email_domain('user@gnail.com'), 'user@gmail.com')

    def test_valid_gmail_unchanged(self):
        self.assertEqual(fix_email_domain('user@gmail.com'), 'user@gmail.com')

    def test_valid_custom_domain_unchanged(self):
        self.assertEqual(fix_email_domain('user@company.org'), 'user@company.org')

    def test_case_insensitive_domain(self):
        self.assertEqual(fix_email_domain('user@Gmail.Con'), 'user@gmail.com')

    def test_preserves_local_part_case(self):
        self.assertEqual(fix_email_domain('John.Doe@gmail.con'), 'John.Doe@gmail.com')

    def test_no_at_sign_returns_unchanged(self):
        self.assertEqual(fix_email_domain('not-an-email'), 'not-an-email')

    def test_empty_string(self):
        self.assertEqual(fix_email_domain(''), '')

    def test_local_part_with_plus(self):
        self.assertEqual(fix_email_domain('user+tag@gamil.com'), 'user+tag@gmail.com')

    def test_all_corrections_are_valid_domains(self):
        """Every correction target should be a real, well-formed domain."""
        for typo, correct in DOMAIN_CORRECTIONS.items():
            self.assertIn('.', correct, f"Correction target '{correct}' for '{typo}' has no dot")
            self.assertFalse(correct.startswith('.'), f"'{correct}' starts with dot")
            self.assertFalse(correct.endswith('.'), f"'{correct}' ends with dot")

    def test_no_correction_maps_to_itself(self):
        """No typo should map to itself — that would be pointless."""
        for typo, correct in DOMAIN_CORRECTIONS.items():
            self.assertNotEqual(typo, correct, f"'{typo}' maps to itself")
