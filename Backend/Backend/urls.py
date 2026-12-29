"""
Django项目的主URL配置
定义了URL路由规则，将URL映射到对应的视图函数
"""

from django.contrib import admin
from django.urls import path, include, re_path

# +++++++++++++++++++++++++++++++++++++++++++++++
from django.conf.urls.static import static
from django.conf import settings
from drf_yasg.views import get_schema_view
from drf_yasg import openapi
from rest_framework import permissions

# Swagger文档配置
schema_view = get_schema_view(
    openapi.Info(
        title="Your Project API",# API文档标题
        default_version='v1', # API版本
        description="API documentation for Your Project",# API描述
        terms_of_service="https://www.example.com/policies/terms/",# 服务条款
        contact=openapi.Contact(email="contact@example.com"),# 联系方式
        license=openapi.License(name="BSD License"),# 许可证
    ),
    public=True, # 公开访问
    permission_classes=(permissions.AllowAny,),# 允许所有用户访问
)

# URL路由配置
urlpatterns = [
    path("admin/", admin.site.urls), # Django管理后台

    # +++++++++++++++++++++++++++++++++++++++++++++++
    path('', include('App.urls')), # 包含App应用的路由
  # Swagger文档路由
    re_path(r'^swagger(?P<format>\.json|\.yaml)$', schema_view.without_ui(cache_timeout=0),
          name='schema-json'),
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT) # 添加媒体文件服务
