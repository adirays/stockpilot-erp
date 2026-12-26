"""Fast in-memory SQLite settings for automated tests."""
import os

os.environ.setdefault('SECRET_KEY', 'test-only-insecure-key-not-for-production')

from .settings import *  # noqa: F403, E402

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': ':memory:',
    }
}
PASSWORD_HASHERS = ['django.contrib.auth.hashers.MD5PasswordHasher']
