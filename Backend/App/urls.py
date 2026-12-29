"""
App应用的URL配置
定义了API端点的URL路由
"""

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import *# 导入所有视图

# 创建默认路由器
router = DefaultRouter()
# 注册视图集
# 注册Role视图集，URL前缀为role
router.register(r'role', RoleViewSet)
# 注册Profile视图集，URL前缀为profile
router.register(r'profile', ProfileViewSet)
# 注册predict视图集，URL前缀为predict
router.register(r'predict', predictViewSet)

# URL模式配置表
urlpatterns = [
    # 包含路由器生成的URL
    path('', include(router.urls)),
    # 搜索API
    path('search/role/', RoleSearchView.as_view()), # 角色搜索
    path('search/profile/', ProfileSearchView.as_view()), # 用户搜索
    path('search/predict/', predictSearchView.as_view()), # 预测结果搜索

    # 用户相关API
    path('check-username/', CheckUsernameView.as_view(), name='check-username'),  # 检查用户名
    path('register/', RegisterView.as_view(), name='register'),# 用户注册
    path('login/', LoginView.as_view(), name='login'),# 用户登录
    path('setting-password/', SettingPasswordView.as_view(), name='setting-password'), # 修改密码
]
