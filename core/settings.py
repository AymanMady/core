"""
Here you can configure the settings for your project.
"""

from pathlib import Path
import os
from dotenv import load_dotenv
# Load environment variables from .env file
load_dotenv()






#====================================================================================#
#============================== General settings= ===================================#
#====================================================================================#
BASE_DIR = Path(__file__).resolve().parent.parent
AUTH_USER_MODEL = "users.User"
WSGI_APPLICATION = 'core.wsgi.application'
ROOT_URLCONF = 'core.urls'
#====================================================================================#





#====================================================================================#
#===================================== SECURITY =====================================#
#====================================================================================#
# keep the secret key used in production secret!
# don't run with debug turned on in production!
#====================================================================================#
SECRET_KEY = 'django-insecure-#hz3j8i3km=p8v%r9#%8fw))9aa)mrmol-c#m60t4qdhstm-x^'
SECURE_HSTS_SECONDS = 31536000
DEBUG = os.environ.get('ENVIRONMENT') != 'production'
ALLOWED_HOSTS = ['*']
APPEND_SLASH=False
#====================================================================================#





#====================================================================================#
#============================== Applications definition ==============================#
#====================================================================================#
INSTALLED_APPS = [
    'rest_framework',
    'rest_framework.authtoken',
    'users',
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'drf_yasg'
]
#====================================================================================#





#====================================================================================#
#================================ Rest Framework ====================================#
#====================================================================================#
REST_FRAMEWORK = {
    'DEFAULT_RENDERER_CLASSES': [
        'rest_framework.renderers.JSONRenderer',
        'rest_framework_xml.renderers.XMLRenderer'
    ],
    'DEFAULT_PARSER_CLASSES': [
        'rest_framework.parsers.JSONParser',
        'rest_framework_xml.parsers.XMLParser',  # Include XMLParser
    ],
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework.authentication.TokenAuthentication',
        'rest_framework.authentication.SessionAuthentication'
    ],
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticated',
    ],
}
#====================================================================================#






#====================================================================================#
#================================== Middleware ======================================#
#====================================================================================#
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
]
#====================================================================================#





#====================================================================================#
#================================== Middleware ======================================#
#====================================================================================#
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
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
#====================================================================================#





#====================================================================================#
#================================== Databases =======================================#
#====================================================================================#
# Uncomment the database configuration you want to use
# and comment out the others.   
#=================================== SQLite =========================================#
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}
#=================================== Mysql ==========================================#
# DATABASES = {
#     'default': {
#         'ENGINE': 'django.db.backends.mysql',
#         'NAME': os.environ.get('MYSQL_DATABASE'),
#         'USER': 'root',
#         'PASSWORD': os.environ.get('MYSQL_ROOT_PASSWORD'),
#         'HOST': os.environ.get('MYSQL_HOST'),
#         'PORT': os.environ.get('MYSQL_PORT'),
#     }
# }
#====================================================================================#





#====================================================================================#
#============================= Password validation ==================================#
#====================================================================================#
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
AUTHENTICATION_BACKENDS = ['django.contrib.auth.backends.ModelBackend']
#====================================================================================#





#====================================================================================#
#============================= Internationalization =================================#
#====================================================================================#
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True
#====================================================================================#





#====================================================================================#
# ======================= Static files (CSS, JavaScript, Images) ====================#
#====================================================================================#
STATIC_URL = 'static/'
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')
MEDIA_URL = '/media/'
#====================================================================================#
