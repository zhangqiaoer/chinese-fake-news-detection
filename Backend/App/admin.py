from django.contrib import admin
from .models import *
#管理员界面配置
@admin.register(Role)
class RoleAdmin(admin.ModelAdmin):# 注册Role模型到管理界面
    list_display = [
        'role_name',
        'description',
        'created_at',
    ]

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):# 注册Profile模型到管理界面
    list_display = [
        'username',
        'password',
        'name',
        'gender',
        'avatar',
        'phone',
        'email',
        'role',
        'dept',
        'notes',
    ]

@admin.register(predict)
class predictAdmin(admin.ModelAdmin):# 注册predict模型到管理界面
    list_display = [
        'input',
        'output',
    ]

