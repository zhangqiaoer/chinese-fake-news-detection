"""
Django数据模型模块
定义了数据库表结构和字段
"""
import os
from uuid import uuid4
from django.db import models

#Model（数据）
"""
  角色模型
  用于管理系统中的用户角色
  """
# 定义Role模型，用于存储用户角色信息
class Role(models.Model):
    # 角色名称字段，最大长度255，允许为空，默认为空字符串
    # verbose_name用于在admin界面显示中文名称
    role_name = models.CharField(max_length=255, verbose_name='角色名称', null=True, blank=True, default='')
    description = models.TextField(verbose_name='角色描述', null=True, blank=True, default='')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间', null=True, blank=True)
    # 角色描述字段，文本类型，允许为空，默认为空字符串
    # 模型的元数据配置
    class Meta:
        # 在admin界面显示的单数名称
        verbose_name = '角色'
        # 在admin界面显示的复数名称
        verbose_name_plural = '角色'
        db_table = 'Role'# 数据库表名
    """
    用户信息模型
    存储系统用户的基本信息
    """
 # 定义Profile模型，用于存储用户详细信息

class Profile(models.Model):
    # 用户名字段，唯一约束，最大长度255
    username = models.CharField(max_length=255, verbose_name='用户名', null=True, blank=True, default='', unique=True)
    # 密码字段，存储加密后的密码
    password = models.CharField(max_length=255, verbose_name='密码', null=True, blank=True, default='')
    name = models.CharField(max_length=255, verbose_name='姓名', null=True, blank=True, default='')
    gender = models.CharField(max_length=255, verbose_name='性别', null=True, blank=True, default='')
    avatar = models.ImageField(upload_to='avatars/', verbose_name='头像', null=True, blank=True, default='avatars/default.png')
    phone = models.CharField(max_length=255, verbose_name='手机号', null=True, blank=True, default='')
    email = models.CharField(max_length=255, verbose_name='邮箱', null=True, blank=True, default='')
    # 关键字段：role 为 null 时表示超级管理员
    role = models.ForeignKey(Role, on_delete=models.SET_NULL, related_name='profiles', verbose_name='角色', null=True, blank=True, default=1)
    dept = models.CharField(max_length=255, verbose_name='所属部门', null=True, blank=True, default='')
    notes = models.TextField(verbose_name='备注', null=True, blank=True, default='')

    class Meta:
        verbose_name = '用户信息'
        verbose_name_plural = '用户信息'
        db_table = 'Profile' # 数据库表名

    """
    预测结果模型
    存储新闻预测的输入和输出结果
    """
class predict(models.Model):
    input = models.TextField(verbose_name='输入内容', null=True, blank=True, default='')
    output = models.CharField(max_length=255, verbose_name='输出结果', null=True, blank=True, default='')

    class Meta:
        verbose_name = '预测结果'
        verbose_name_plural = '预测结果'
        db_table = 'predict' # 数据库表名


