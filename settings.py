from pathlib import Path
import os

BASE_DIR = Path(__file__).resolve().parent.parent

# Templates
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],  # Project-level templates folder
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

# Static files (CSS, JavaScript, Images)
STATIC_URL = '/static/'
STATICFILES_DIRS = [
    BASE_DIR / 'static',  # Project-level static folder
]
STATIC_ROOT = BASE_DIR / 'staticfiles'  # For collectstatic in production

# Media files (User uploads like company_logo)
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# Create folders if they don't exist
os.makedirs(BASE_DIR / 'static', exist_ok=True)
os.makedirs(BASE_DIR / 'media', exist_ok=True)
