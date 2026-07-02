import os  # Προστέθηκε για την επίλυση του NameError
from pathlib import Path

# 1. ΒΑΣΙΚΕΣ ΔΙΑΔΡΟΜΕΣ (PATHS)
# Ορίζει τον αρχικό κατάλογο του project (εκεί που βρίσκεται το manage.py)
BASE_DIR = Path(__file__).resolve().parent.parent


# 2. ΡΥΘΜΙΣΕΙΣ ΑΣΦΑΛΕΙΑΣ (SECURITY)
# Κρατήστε το μυστικό κλειδί κρυφό στην παραγωγή
SECRET_KEY = 'django-insecure-unihub-super-secret-key-for-university-project'

# Ανάπτυξη: True, Παραγωγή: False
DEBUG = True

ALLOWED_HOSTS = ['*']


# 3. ΟΡΙΣΜΟΣ ΕΦΑΡΜΟΓΩΝ (INSTALLED APPS)
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    
    # Η δική σου εφαρμογή (UniHub App)
    'hub.apps.HubConfig', 
]


# 4. MIDDLEWARE
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

# Κεντρικό αρχείο URLs
ROOT_URLCONF = 'unihub_project.urls' 


# 5. ΡΥΘΜΙΣΕΙΣ TEMPLATES
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        # Αναζήτηση templates και σε κεντρικό επίπεδο αν χρειαστεί
        'DIRS': [os.path.join(BASE_DIR, 'templates')],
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

WSGI_APPLICATION = 'unihub_project.wsgi.application'


# 6. ΒΑΣΗ ΔΕΔΟΜΕΝΩΝ (DATABASES)
# Σύνδεση με το αρχείο db.sqlite3 που βρίσκεται στον αρχικό φάκελο
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}


# 7. ΕΠΙΚΥΡΩΣΗ ΣΥΝΘΗΜΑΤΙΚΩΝ (PASSWORD VALIDATION)
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# 8. ΔΙΕΘΝΟΠΟΙΗΣΗ 
LANGUAGE_CODE = 'el-gr'  # Ελληνικά για τα μηνύματα και τις φόρμες
TIME_ZONE = 'Europe/Athens'  # Ώρα Ελλάδος για τα uploads
USE_I18N = True
USE_TZ = True


# 9. ΣΤΑΤΙΚΑ ΑΡΧΕΙΑ 
STATIC_URL = '/static/'
STATICFILES_DIRS = [
    os.path.join(BASE_DIR, 'static'),
]
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')


# 10. ΜΕΤΑΦΟΡΤΩΜΕΝΑ ΑΡΧΕΙΑ ΦΟΙΤΗΤΩΝ 
MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')


# 11. ΡΥΘΜΙΣΕΙΣ ΑΝΑΚΑΤΕΥΘΥΝΣΗΣ ΣΥΝΔΕΣΗΣ 
LOGIN_URL = 'hub:login'
LOGIN_REDIRECT_URL = 'index'
LOGOUT_REDIRECT_URL = 'index'


# Default auto-created primary key field type
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'