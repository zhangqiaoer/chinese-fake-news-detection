"""
Django项目配置文件
包含项目的基本设置、数据库配置、安全设置等
"""
import os
import secrets
from pathlib import Path

# 项目根目录路径
BASE_DIR = Path(__file__).resolve().parent.parent


# 安全相关设置
SECRET_KEY = os.environ.get("DJANGO_SECRET_KEY") or secrets.token_urlsafe(48)

# 调试模式开关，生产环境应设为False
DEBUG = True
# 允许访问的主机列表
ALLOWED_HOSTS = ['10.18.1.48', 'localhost', '127.0.0.1', '0.0.0.0']

# 已安装的应用列表

INSTALLED_APPS = [
    "django.contrib.admin",# 管理后台
    "django.contrib.auth", # 认证系统
    "django.contrib.contenttypes",# 内容类型框架
    "django.contrib.sessions",  # 会话框架
    "django.contrib.messages", # 消息框架
    "django.contrib.staticfiles", # 静态文件管理

    'App',                      # 自定义应用

    'corsheaders',             # 跨域资源共享支持
    'rest_framework',           # Django REST framework
    'rest_framework.authtoken',   # REST framework的token认证
    'drf_yasg',                   # Swagger文档生成

    #'csp'                                       # ++++++++++++++++++
]

# 中间件配置
MIDDLEWARE = [

    "django.middleware.security.SecurityMiddleware",# 安全中间件
    "django.contrib.sessions.middleware.SessionMiddleware", # 会话中间件
    "django.middleware.common.CommonMiddleware",# 通用中间件
    'corsheaders.middleware.CorsMiddleware',       # 跨域中间件                  # ++++++++++++++++++
    # "django.middleware.csrf.CsrfViewMiddleware",                  # ------------------
    "django.contrib.auth.middleware.AuthenticationMiddleware",  # 认证中间件
    "django.contrib.messages.middleware.MessageMiddleware", # 消息中间件
    "django.middleware.clickjacking.XFrameOptionsMiddleware",  # 点击劫持保护
   # 'csp.middleware.CSPMiddleware',                                 # ++++++++++++++++++

]

# URL配置
ROOT_URLCONF = "Backend.urls"

# 模板配置
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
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

# WSGI应用配置
WSGI_APPLICATION = "Backend.wsgi.application"

# Database
# https://docs.djangoproject.com/en/5.0/ref/settings/#databases

# 数据库配置
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}

# DATABASES = {
#     "default": {
#         "ENGINE": "django.db.backends.mysql",
#         "NAME": "fakenewsdetect",  # 数据库名称
#         "USER": "root",  # 数据库用户名
#         "HOST": "localhost",  # 数据库主机，如果是本地数据库，使用 'localhost' 或 '127.0.0.1'
#         "PORT": "3306",  # 数据库端口，默认是 3306
#         "OPTIONS": {
#             "charset": "utf8mb4",  # 设置字符集
#             "init_command": "SET sql_mode='STRICT_TRANS_TABLES'",  # 设置SQL模式
#         },
#         "TIME_ZONE": "Asia/Shanghai",  # 设置时区
#     }
# }


# 密码验证器配置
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

# 国际化设置
LANGUAGE_CODE = 'zh-Hans' # 中文语言

TIME_ZONE = 'Asia/Shanghai'# 上海时区

USE_I18N = True # 启用国际化

USE_TZ = True# 使用时区

# 静态文件配置
STATIC_URL = "static/"


# 默认主键字段类型
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
# 跨域设置
CORS_ORIGIN_ALLOW_ALL = True # 允许所有来源的跨域请求
CORS_ALLOW_CREDENTIALS = True# 允许跨域请求携带认证信息

# 内容安全策略设置
CSP_DEFAULT_SRC = ("'self'", '*')
CSP_STYLE_SRC = ("'self'", "'unsafe-inline'", "https://fonts.googleapis.com", '*')
CSP_FONT_SRC = ("'self'", "data:", "https://fonts.gstatic.com", '*')
CSP_SCRIPT_SRC = ("'self'", "blob:", "'unsafe-inline'", '*')
CSP_WORKER_SRC = ("'self'", "blob:", '*')
CSP_IMG_SRC = ("'self'", "data:", '*')
CSP_CONNECT_SRC = ("'self'", "http://localhost:8000", '*')
CSP_OBJECT_SRC = ("'none'", '*')
CSP_MEDIA_SRC = ("'self'", '*')
CSP_FRAME_SRC = ("'self'", "http://127.0.0.1:7860", '*')
CSP_FRAME_ANCESTORS = ("'self'", "http://127.0.0.1:5173", "http://localhost:8000", '*')

# 媒体文件配置
MEDIA_ROOT = os.path.join(BASE_DIR, 'media') # 媒体文件存储路径
MEDIA_URL = '/media/'# 媒体文件URL前缀


REST_FRAMEWORK = {
    'DEFAULT_RENDERER_CLASSES': (
        'rest_framework.renderers.JSONRenderer',
        # ...
    ),
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 10,
    # ...
}