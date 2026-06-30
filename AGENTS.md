# django-auto-fix-emails

Reusable Django app that auto-corrects common email domain typos (e.g. `gmail.con` → `gmail.com`) during form validation.

## Structure

- `corrector.py` — `DOMAIN_CORRECTIONS` dict and `fix_email_domain()` pure function
- `mixins.py` — Legacy `EmailTypoFixerMixin` (not recommended, see below)
- `tests.py` — unit tests (run with any Django test runner)

## Usage

Import `fix_email_domain` and call it at the top of your form's `clean_email()`,
**before** any uniqueness checks. This ensures the corrected email is what gets
checked against the database.

```python
from django_auto_fix_emails.corrector import fix_email_domain

class RegistrationForm(forms.ModelForm):
    def clean_email(self):
        email = fix_email_domain(self.cleaned_data['email'])
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("Email already in use.")
        return email.lower()
```

### Why not the mixin?

`EmailTypoFixerMixin` exists but has two problems:

1. If your form defines its own `clean_email()` (most do), the mixin is silently
   bypassed — Python's MRO calls the concrete class's method and never reaches the
   mixin.
2. Even when the mixin does fire, it runs correction *after* the parent's uniqueness
   check, so `user@gmail.con` passes the duplicate check, gets corrected to
   `user@gmail.com`, and can collide on save.

Calling `fix_email_domain()` directly avoids both issues.

## Adding new typo corrections

Edit `DOMAIN_CORRECTIONS` in `corrector.py`. Each key is a misspelled domain, each
value is the correct domain. Corrections are logged at WARNING level so you can
monitor what's being caught in production.

## Running tests

```bash
cd /Users/Shared/github/django-auto-fix-emails
DJANGO_SETTINGS_MODULE=test_settings python -m django test django_auto_fix_emails
```
