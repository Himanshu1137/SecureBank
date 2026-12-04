
"""
Django settings for SecureBank project.
Local Development: SQLite
Production Deployment: PostgreSQL + Render
"""

from pathlib import Path
import os
import dj_database_url

# =====================================================
# BASE DIRECTORY
# =====================================================

BASE_DIR = Path(__file__).resolve(strict=True).parent.parent


# =====================================================
# LOAD ENVIRONMENT VARIABLES
# =====================================================

_env_file = BASE_DIR / ".env"

if _env_file.exists():
    for line in _env_file.read_text(encoding="utf-8").splitlines():
        line = line.strip()

        if line and not line.startswith("#") and "=" in line:
            key, value = line.split("=", 1)
            os.environ.setdefault(
                key.strip(),
                value.strip().strip('"').strip("'")
            )


# =====================================================
# SECURITY SETTINGS
# =====================================================

DEBUG = os.environ.get("DEBUG", "True").lower() == "true"

SECRET_KEY = os.environ.get("SECRET_KEY", "")

if not DEBUG and (
    len(SECRET_KEY) < 32 or "change-me" in SECRET_KEY.lower()
):
    from django.core.exceptions import ImproperlyConfigured

    raise ImproperlyConfigured(
        "Production requires a strong SECRET_KEY of at least 32 characters."
    )

SECRET_KEY = SECRET_KEY or "dev-only-change-me-in-production"

ALLOWED_HOSTS = [
    host.strip()
    for host in os.environ.get(
        "ALLOWED_HOSTS",
        "127.0.0.1,localhost"
    ).split(",")
    if host.strip()
]

if not DEBUG:
    SECURE_SSL_REDIRECT = True
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True
    SECURE_CONTENT_TYPE_NOSNIFF = True
    X_FRAME_OPTIONS = "DENY"


# =====================================================
# DATABASE CONFIGURATION
# SQLite: Local
# PostgreSQL: Production
# =====================================================

DATABASE_URL = os.environ.get("DATABASE_URL", "")

if DATABASE_URL:
    DATABASES = {
        "default": dj_database_url.config(
            default=DATABASE_URL,
            conn_max_age=600,
            ssl_require=not DEBUG
        )
    }
else:
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.sqlite3",
            "NAME": BASE_DIR / "db.sqlite3",
        }
    }


# =====================================================
# REDIS CACHE CONFIGURATION
# =====================================================

REDIS_CACHE_URL = os.environ.get("REDIS_CACHE_URL", "")

if REDIS_CACHE_URL:
    CACHES = {
        "default": {
            "BACKEND": "django.core.cache.backends.redis.RedisCache",
            "LOCATION": REDIS_CACHE_URL,
        }
    }
else:
    CACHES = {
        "default": {
            "BACKEND": "django.core.cache.backends.locmem.LocMemCache",
        }
    }


# =====================================================
# APPLICATION DEFINITION
# =====================================================

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",

    "django_celery_beat",

    "accounts",
    "core",
    "transactions",
    "ai_assistant",
    "services",
    "api",
]


# =====================================================
# MIDDLEWARE
# =====================================================

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",

    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]


# =====================================================
# URL AND USER CONFIGURATION
# =====================================================

ROOT_URLCONF = "banking_system.urls"

AUTH_USER_MODEL = "accounts.User"

WSGI_APPLICATION = "banking_system.wsgi.application"


# =====================================================
# TEMPLATES
# =====================================================

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",

        "DIRS": [BASE_DIR / "templates"],

        "APP_DIRS": True,

        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]


# =====================================================
# PASSWORD VALIDATION
# =====================================================

AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.MinimumLengthValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.CommonPasswordValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.NumericPasswordValidator",
    },
]


# =====================================================
# INTERNATIONALIZATION
# =====================================================

LANGUAGE_CODE = "en-us"

TIME_ZONE = "Asia/Kolkata"

USE_I18N = True

USE_TZ = True


# =====================================================
# STATIC FILES
# =====================================================

STATIC_URL = "/static/"

STATICFILES_DIRS = [
    BASE_DIR / "static"
]

STATIC_ROOT = BASE_DIR / "staticfiles"

STORAGES = {
    "default": {
        "BACKEND": "django.core.files.storage.FileSystemStorage",
    },
    "staticfiles": {
        "BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage",
    },
}


# =====================================================
# DEFAULT PRIMARY KEY
# =====================================================

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"


# =====================================================
# SECUREBANK CONFIGURATION
# =====================================================

ACCOUNT_NUMBER_START_FROM = 1000000000

MINIMUM_DEPOSIT_AMOUNT = 10

MINIMUM_WITHDRAWAL_AMOUNT = 10


# =====================================================
# LOGIN CONFIGURATION
# =====================================================

LOGIN_REDIRECT_URL = "home"


# =====================================================
# CELERY CONFIGURATION
# =====================================================

CELERY_BROKER_URL = os.environ.get(
    "CELERY_BROKER_URL",
    os.environ.get("REDIS_CACHE_URL", "redis://localhost:6379")
)

CELERY_RESULT_BACKEND = os.environ.get(
    "CELERY_RESULT_BACKEND",
    os.environ.get("REDIS_CACHE_URL", "redis://localhost:6379")
)

CELERY_ACCEPT_CONTENT = ["application/json"]

CELERY_TASK_SERIALIZER = "json"

CELERY_RESULT_SERIALIZER = "json"

CELERY_TIMEZONE = TIME_ZONE


# =====================================================
# REST API CONFIGURATION
# =====================================================

API_TOKEN_MAX_AGE = 60 * 60 * 24 * 7

FRONTEND_DIR = BASE_DIR.parent / "frontend"


# =====================================================
# BANKING CONFIGURATION
# =====================================================

BANK_NAME = "SecureBank"

BANK_IFSC = "SECB0000001"


# =====================================================
# AI ASSISTANT CONFIGURATION
# =====================================================

ANTHROPIC_API_KEY = os.environ.get("ANTHROPIC_API_KEY", "")

ANTHROPIC_MODEL = os.environ.get(
    "ANTHROPIC_MODEL",
    "claude-sonnet-5-5"
)


# =====================================================
# WHATSAPP BUSINESS CLOUD API
# =====================================================

WHATSAPP_VERIFY_TOKEN = os.environ.get(
    "WHATSAPP_VERIFY_TOKEN",
    "securebank-verify"
)

WHATSAPP_TOKEN = os.environ.get("WHATSAPP_TOKEN", "")

WHATSAPP_PHONE_ID = os.environ.get("WHATSAPP_PHONE_ID", "")

WHATSAPP_APP_SECRET = os.environ.get("WHATSAPP_APP_SECRET", "")


# =====================================================
# SMS CONFIGURATION
# =====================================================

MSG91_AUTHKEY = os.environ.get("MSG91_AUTHKEY", "")

SMS_PROVIDER = os.environ.get(
    "SMS_PROVIDER",
    ""
).lower()

MSG91_TEMPLATE_ID = os.environ.get("MSG91_TEMPLATE_ID", "")

FAST2SMS_KEY = os.environ.get("FAST2SMS_KEY", "")

TWILIO_SID = os.environ.get("TWILIO_SID", "")

TWILIO_TOKEN = os.environ.get("TWILIO_TOKEN", "")

TWILIO_FROM = os.environ.get("TWILIO_FROM", "")


# =====================================================
# OTP CONFIGURATION
# =====================================================

OTP_DEV_MODE = (not SMS_PROVIDER) and DEBUG

LOGIN_OTP = os.environ.get(
    "LOGIN_OTP",
    "True"
).lower() == "true"

HIGH_VALUE_TRANSFER = 10000


# =====================================================
# KYC CONFIGURATION
# =====================================================

KYC_DOC_DIR = BASE_DIR / "private_media" / "kyc"

KYC_MAX_BYTES = 2 * 1024 * 1024

KYC_REQUIRE_REVIEW = os.environ.get(
    "KYC_REQUIRE_REVIEW",
    "True"
).lower() == "true"


# =====================================================
# CSRF TRUSTED ORIGINS
# Configure FRONTEND_URL in Render
# =====================================================

FRONTEND_URL = os.environ.get("FRONTEND_URL", "")

CSRF_TRUSTED_ORIGINS = [
    origin.strip()
    for origin in os.environ.get(
        "CSRF_TRUSTED_ORIGINS",
        FRONTEND_URL
    ).split(",")
    if origin.strip()
]


# =====================================================
# CORS CONFIGURATION
# Requires django-cors-headers if frontend is separate.
# =====================================================

CORS_ALLOWED_ORIGINS = [
    origin.strip()
    for origin in os.environ.get(
        "CORS_ALLOWED_ORIGINS",
        FRONTEND_URL
    ).split(",")
    if origin.strip()
]
