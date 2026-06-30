# django-auto-fix-emails

Reusable Django app that auto-corrects common email domain typos (e.g. `gmail.con` → `gmail.com`) during form validation.

## Structure

- `corrector.py` — `DOMAIN_CORRECTIONS` dict and `fix_email_domain()` pure function
- `mixins.py` — `EmailTypoFixerMixin` form mixin
- `tests.py` — unit tests (run with any Django test runner)

## Usage

Add `EmailTypoFixerMixin` as the first parent on any form with a `clean_email()` method.

## Running tests

```bash
cd /Users/Shared/github/django-auto-fix-emails
DJANGO_SETTINGS_MODULE=test_settings python -m django test django_auto_fix_emails
```
