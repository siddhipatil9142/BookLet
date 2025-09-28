import os
from pathlib import Path
from mongoengine import connect


BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = 'PhDekOEoZb-LfPkuo2rcOK3xinaawH2XfnHp-G4bEbqr9QUh9BtXCgaH9gIElOcpsuE'
DEBUG = True
ALLOWED_HOSTS = []


INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'users',
    'books',
    'widget_tweaks',
]


MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
]


ROOT_URLCONF = 'booklet_project.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],  # C:/Users/Admin/booklet_project/templates
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]


WSGI_APPLICATION = 'booklet_project.wsgi.application'


connect(
    db="booklet_db",
    host="mongodb+srv://siddhi230907_db_user:siddhi9142@secondhandmarketplace.2wljcr9.mongodb.net/secondhand_marketplace?retryWrites=true&w=majority"
)


SESSION_ENGINE = "django.contrib.sessions.backends.file"
SESSION_FILE_PATH = BASE_DIR / "sessions"
os.makedirs(SESSION_FILE_PATH, exist_ok=True)


STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / "static"]


MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'
os.makedirs(MEDIA_ROOT, exist_ok=True)


# DATABASES = {
#     'default': {
#         'ENGINE': 'django.db.backends.sqlite3',  # required by Django
#         'NAME': BASE_DIR / 'db.sqlite3',
#     }
# }

