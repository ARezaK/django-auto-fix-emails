from .corrector import fix_email_domain


class EmailTypoFixerMixin:
    """
    Form mixin that auto-corrects common email domain typos.

    Add this as the FIRST parent class on any form that has a
    clean_email() method:

        class RegistrationForm(EmailTypoFixerMixin, forms.ModelForm):
            ...

    The mixin calls the parent clean_email() first (so uniqueness
    checks, format validation, etc. still run), then applies domain
    correction to the result.

    If the parent form doesn't define clean_email(), this falls back
    to reading self.cleaned_data['email'] directly.
    """

    def clean_email(self):
        # Let the parent chain do its validation first.
        if hasattr(super(), 'clean_email'):
            email = super().clean_email()
        else:
            email = self.cleaned_data.get('email', '')
        return fix_email_domain(email)
