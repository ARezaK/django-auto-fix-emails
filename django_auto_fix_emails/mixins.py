# This module is kept for backward compatibility but is not recommended.
# Use fix_email_domain() directly in your clean_email() method instead.
# See AGENTS.md for usage examples.

from .corrector import fix_email_domain


class EmailTypoFixerMixin:
    """
    Form mixin that auto-corrects common email domain typos.

    WARNING: This mixin only works if your concrete form class does NOT
    define its own clean_email(). If it does, this mixin is silently
    bypassed due to Python's MRO. It also runs correction AFTER the
    parent's uniqueness check, which can cause duplicate-email issues.

    Preferred approach — call fix_email_domain() directly::

        from django_auto_fix_emails.corrector import fix_email_domain

        class RegistrationForm(forms.ModelForm):
            def clean_email(self):
                email = fix_email_domain(self.cleaned_data['email'])
                # uniqueness check runs on the CORRECTED email
                if User.objects.filter(email__iexact=email).exists():
                    raise forms.ValidationError("Email already in use.")
                return email.lower()
    """

    def clean_email(self):
        if hasattr(super(), 'clean_email'):
            email = super().clean_email()
        else:
            email = self.cleaned_data.get('email', '')
        return fix_email_domain(email)
