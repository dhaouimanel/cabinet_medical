from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = 'django-insecure-m1=ock(e0x@!v&eji4rq=s+6@o&^$j*^^32!dm%f_*21*%n3zm'

DEBUG = True

ALLOWED_HOSTS = []


# ------------------------------
#       APPLICATIONS
# ------------------------------

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    # Notre application
    'core',
]


# ------------------------------
#       MIDDLEWARE
# ------------------------------

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]


ROOT_URLCONF = 'cabinet_medical.urls'


# ------------------------------
#       TEMPLATES
# ------------------------------

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [
            BASE_DIR / 'core' / 'templates'   # très important !
        ],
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


WSGI_APPLICATION = 'cabinet_medical.wsgi.application'


# ------------------------------
#       DATABASE
# ------------------------------

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}


# ------------------------------
#       VALIDATION MDP
# ------------------------------

AUTH_PASSWORD_VALIDATORS = []
# (tu ne fais pas de login → aucun besoin des validateurs)


# ------------------------------
#       LANGUE ET TIMEZONE
# ------------------------------

LANGUAGE_CODE = 'fr'

TIME_ZONE = 'Africa/Tunis'

USE_I18N = True
USE_TZ = True


# ------------------------------
#       STATIC FILES
# ------------------------------

STATIC_URL = '/static/'

STATICFILES_DIRS = [
    BASE_DIR / 'core' / 'static'
]


DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
