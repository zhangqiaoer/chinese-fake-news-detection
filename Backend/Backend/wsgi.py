"""
WSGI config for Backend project.
配置WSGI服务器，用于传统Web服务器
"""
import os

from django.core.wsgi import get_wsgi_application
# 设置Django的默认设置模块
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "Backend.settings")
# 获取WSGI应用实例
application = get_wsgi_application()
