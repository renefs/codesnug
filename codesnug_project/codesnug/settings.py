# -*- coding: utf-8 -*-
"""
Django settings for codesnug project.

For more information on this file, see
https://docs.djangoproject.com/en/1.6/topics/settings/

For the full list of settings and their values, see
https://docs.djangoproject.com/en/1.6/ref/settings/
"""

# Build paths inside the project like this: os.path.join(BASE_DIR, ...)
import os
import logging
BASE_DIR = os.path.dirname(os.path.dirname(__file__))


# Quick-start development settings - unsuitable for production
# See https://docs.djangoproject.com/en/1.6/howto/deployment/checklist/

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = 'poa@ta2cf=w+ah2pofe_+j-_iavyztlsw(wq_91+rz($5%7ni4'

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True

TEMPLATE_DEBUG = True

ALLOWED_HOSTS = []

SITE_NAME = 'Codesnug'

# Application definition

INSTALLED_APPS = (
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    #Project
    'codesnug',
    'codesnug.goals',
    'codesnug.users',
    'codesnug.search',
    'codesnug.api',
    #Others
    'sslserver',
    'south',
    'djangosecure',
    'registration',
    'django_bootstrap_breadcrumbs',
    'widget_tweaks',
    'uuidfield',
    'django_ajax',
    'selectable',
    'awesome_avatar',
    'cookielaw',
    'braces',
    'captcha',
    'haystack',
    'rest_framework',
)

# Haystack configuration
HAYSTACK_CONNECTIONS = {
    'default': {
        'ENGINE': 'haystack.backends.whoosh_backend.WhooshEngine',
        'PATH': os.path.join(os.path.dirname(__file__), 'whoosh_index'),
        },
    }

MIDDLEWARE_CLASSES = (
    #added
    'codesnug.custom_middlewares.SecureRequestPropagationMiddleware',
    'sslify.middleware.SSLifyMiddleware',
    #'djangosecure.middleware.SecurityMiddleware',
    #end-added
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.locale.LocaleMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
)

TEMPLATE_CONTEXT_PROCESSORS = (
    'django.core.context_processors.i18n',
    'django.contrib.auth.context_processors.auth',
    'django.contrib.messages.context_processors.messages',
    #3rd party
    "django.core.context_processors.request",
)

ROOT_URLCONF = 'codesnug.urls'

WSGI_APPLICATION = 'codesnug.wsgi.application'

SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_FRAME_DENY = True
SECURE_CONTENT_TYPE_NOSNIFF = True
SECURE_BROWSER_XSS_FILTER = True
#SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')

# Database
# https://docs.djangoproject.com/en/1.6/ref/settings/#databases

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql_psycopg2', # Add 'postgresql_psycopg2', 'mysql', 'sqlite3' or 'oracle'.
        'NAME': 'codesnug',                      # Or path to database file if using sqlite3.
        'USER': '',                      # Not used with sqlite3.
        'PASSWORD': '',                  # Not used with sqlite3.
        'HOST': '',                      # Set to empty string for localhost. Not used with sqlite3.
        'PORT': '',                      # Set to empty string for default. Not used with sqlite3.
    }
}

# Internationalization
# https://docs.djangoproject.com/en/1.6/topics/i18n/

LANGUAGES = (
    ('en', 'English'),
    ('es', 'Spanish'),
)

LANGUAGE_CODE = 'en'

TIME_ZONE = 'Europe/Madrid'

USE_I18N = True

USE_L10N = True

USE_TZ = True

# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/1.6/howto/static-files/
STATIC_ROOT = os.path.join(BASE_DIR, 'static')
STATIC_URL = 'https://codesnug:8890/static/'

#STATICFILES_DIRS = (
#    os.path.join(BASE_DIR, "static"),
#)

LOCALE_PATHS = (
    os.path.join(BASE_DIR, "locale"),
)

#Añadido para cargar las plantillas
TEMPLATE_DIRS = (
    # Put strings here, like "/home/html/django_templates" or "C:/www/django/templates".
    # Always use forward slashes, even on Windows.
    # Don't forget to use absolute paths, not relative paths.
    os.path.join(os.path.dirname(__file__), 'templates').replace('\\', '/'),
)

LANGUAGE_CHOICES = (('abap', 'ABAP'),
                    ('actionscript', 'ActionScript'),
                    ('ada', 'ADA'),
                    ('apache_conf', 'Apache Conf'),
                    ('asciidoc', 'AsciiDoc'),
                    ('assembly_x86', 'Assembly x86'),
                    ('autohotkey', 'AutoHotKey'),
                    ('batchfile', 'BatchFile'),
                    ('c9search', 'C9Search'),
                    ('c_cpp', 'C/C++'),
                    ('cirru', 'Cirru'),
                    ('clojure', 'Clojure'),
                    ('cobol', 'Cobol'),
                    ('coffee', 'CoffeeScript'),
                    ('coldfusion', 'ColdFusion'),
                    ('csharp', 'C#'),
                    ('css', 'CSS'),
                    ('curly', 'Curly'),
                    ('d', 'D'),
                    ('dart', 'Dart'),
                    ('diff', 'Diff'),
                    ('dot', 'Dot'),
                    ('erlang', 'Erlang'),
                    ('ejs', 'EJS'),
                    ('forth', 'Forth'),
                    ('ftl', 'FreeMarker'),
                    ('gherkin', 'Gherkin'),
                    ('glsl', 'Glsl'),
                    ('golang', 'Go'),
                    ('groovy', 'Groovy'),
                    ('haml', 'HAML'),
                    ('handlebars', 'Handlebars'),
                    ('haskell', 'Haskell'),
                    ('haxe', 'haXe'),
                    ('html', 'HTML'),
                    ('html_ruby', 'HTML (Ruby)'),
                    ('ini', 'INI'),
                    ('jack', 'Jack'),
                    ('jade', 'Jade'),
                    ('java', 'Java'),
                    ('javascript', 'JavaScript'),
                    ('json', 'JSON'),
                    ('jsoniq', 'JSONiq'),
                    ('jsp', 'JSP'),
                    ('jsx', 'JSX'),
                    ('julia', 'Julia'),
                    ('latex', 'LaTeX'),
                    ('less', 'LESS'),
                    ('liquid', 'Liquid'),
                    ('lisp', 'Lisp'),
                    ('livescript', 'LiveScript'),
                    ('logiql', 'LogiQL'),
                    ('lsl', 'LSL'),
                    ('lua', 'Lua'),
                    ('luapage', 'LuaPage'),
                    ('lucene', 'Lucene'),
                    ('makefile', 'Makefile'),
                    ('matlab', 'MATLAB'),
                    ('markdown', 'Markdown'),
                    ('mel', 'MEL'),
                    ('mysql', 'MySQL'),
                    ('mushcode', 'MUSHCode'),
                    ('nix', 'Nix'),
                    ('objectivec', 'Objective-C'),
                    ('ocaml', 'OCaml'),
                    ('pascal', 'Pascal'),
                    ('perl', 'Perl'),
                    ('pgsql', 'pgSQL'),
                    ('php', 'PHP'),
                    ('powershell', 'Powershell'),
                    ('prolog', 'Prolog'),
                    ('properties', 'Properties'),
                    ('protobuf', 'Protobuf'),
                    ('python', 'Python'),
                    ('r', 'R'),
                    ('rdoc', 'RDoc'),
                    ('rhtml', 'RHTML'),
                    ('ruby', 'Ruby'),
                    ('rust', 'Rust'),
                    ('sass', 'SASS'),
                    ('scad', 'SCAD'),
                    ('scala', 'Scala'),
                    ('smarty', 'Smarty'),
                    ('scheme', 'Scheme'),
                    ('scss', 'SCSS'),
                    ('sh', 'SH'),
                    ('sjs', 'SJS'),
                    ('space', 'Space'),
                    ('snippets', 'snippets'),
                    ('soy_template', 'Soy Template'),
                    ('sql', 'SQL'),
                    ('stylus', 'Stylus'),
                    ('svg', 'SVG'),
                    ('tcl', 'Tcl'),
                    ('tex', 'Tex'),
                    ('text', 'Text'),
                    ('textile', 'Textile'),
                    ('toml', 'Toml'),
                    ('twig', 'Twig'),
                    ('typescript', 'Typescript'),
                    ('vbscript', 'VBScript'),
                    ('velocity', 'Velocity'),
                    ('verilog', 'Verilog'),
                    ('xml', 'XML'),
                    ('xquery', 'XQuery'),
                    ('yaml', 'YAML'),)

SELECTABLE_WORKSPACE_PERMISSIONS = (
    (2, 'Subscriber'),
    (1, 'Editor'),
)

WORKSPACE_PERMISSIONS = (
    (0, 'Admin'),
    (1, 'Editor'),
    (2, 'Subscriber')
)

VERSIONS_LIMIT = 10

#AUTH_PROFILE_MODULE = "users.UserProfile"
AUTH_USER_MODEL = "users.MyUser"

DATE_INPUT_FORMATS = ('%d/%m/%Y', '%Y-%m-%d', '%m/%d/%Y')

#Email
EMAIL_HOST = 'smtp.webfaction.com'
EMAIL_HOST_USER = 'codesnug_registration'
EMAIL_HOST_PASSWORD = 'ddUp6r*ce7qq#Bewo'
DEFAULT_FROM_EMAIL = '(Codesnug) Codesnug Support registration@codesnug.com'
DEFAULT_TO_EMAIL = 'renefs87@gmail.com'
SERVER_EMAIL = 'registration@codesnug.com'

#Django Registration
ACCOUNT_ACTIVATION_DAYS = 7
REGISTRATION_OPEN = True
LOGIN_REDIRECT_URL = '/'

AWESOME_AVATAR = {
    'width': 200,
    'height': 200,
    'select_area_width': 200,
    'select_area_height': 200,
    'save_quality': 90,
    'save_format': 'jpeg',
    'max_upload_size': 524288
}

MEDIA_ROOT = STATIC_ROOT + '/users/'
MEDIA_URL= STATIC_URL + 'users/'
FILE_UPLOAD_MAX_MEMORY_SIZE = 0.5
MAX_UPLOAD_SIZE = '524288' # 0.5MB

LOGGING = {
    'version': 1,
    'formatters': {
        'verbose': {
            'format': '%(levelname)s %(asctime)s %(module)s %(process)d %(thread)d %(message)s'
        },
        'simple': {
            'format': '%(levelname)s %(message)s'
        },
        },
    'handlers': {
        'console': {
            'level': 'DEBUG',
            'class': 'logging.StreamHandler',
            'formatter': 'simple'
        },
        'file': {
            'level': 'DEBUG',
            'class': 'logging.FileHandler',
            'filename': 'mysite.log',
            'formatter': 'simple'
        },
        },
    'loggers': {
        'django': {
            'handlers': ['file'],
            'level': 'ERROR', #Set to DEBUG to log DB queries
            'propagate': True,
            },
        }
}

if DEBUG:
    # will output to your console
    logging.basicConfig(
        level = logging.DEBUG,
        format = '%(asctime)s %(levelname)s %(message)s',
        )
else:
    # will output to logging file
    logging.basicConfig(
        level = logging.DEBUG,
        format = '%(asctime)s %(levelname)s %(message)s',
        filename = '/my_log_file.log',
        filemode = 'a'
    )

RECAPTCHA_PUBLIC_KEY = '6Ld2bfcSAAAAANZNb5yi5phT6IaehR734ySbhBGd'
RECAPTCHA_PRIVATE_KEY = '6Ld2bfcSAAAAAKLZsZuGYuq-SXFVNIpAz9eZ8DCT'
RECAPTCHA_USE_SSL = True

SOUTH_TESTS_MIGRATE = False

HAYSTACK_SIGNAL_PROCESSOR = 'haystack.signals.RealtimeSignalProcessor'

REST_FRAMEWORK = {
    'DEFAULT_PERMISSION_CLASSES': (
        'rest_framework.permissions.IsAuthenticated',
    ),
    'PAGINATE_BY': 10
}