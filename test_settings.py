SECRET_KEY = 'test-secret-key'
INSTALLED_APPS = [
    'django_auto_fix_emails',
]
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': ':memory:',
    }
}
