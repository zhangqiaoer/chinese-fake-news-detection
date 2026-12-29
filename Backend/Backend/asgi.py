"""
ASGI config for Backend project.
配置ASGI服务器，用于异步Web服务器
"""


import os

from django.core.asgi import get_asgi_application
# 设置Django的默认设置模块
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "Backend.settings")


# 获取ASGI应用实例
application = get_asgi_application()
