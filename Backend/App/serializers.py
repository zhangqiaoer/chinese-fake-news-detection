"""
Django序列化器模块
用于数据验证和序列化/反序列化
"""

#将数据库模型转换为JSON格式
#验证输入数据
#处理数据转换和格式化
#控制哪些字段可以被序列化/反序列化
# 导入DRF的序列化器模块
from .models import *  # 导入所有模型
from rest_framework import serializers  # 导入序列化器基类


# """
# 用户登录序列化器
# 用于验证登录请求的数据
# """
class UserLoginSerializer(serializers.Serializer):
    username = serializers.CharField()# 用户名字段
    password = serializers.CharField(write_only=True)# 密码仅用于输入

    # """
    # 角色序列化器
    # 用于角色数据的序列化和反序列化
    # """
class RoleSerializer(serializers.ModelSerializer):
    # 使用ModelSerializer自动生成序列化字段
    created_at = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S', allow_null=True, required=False)
    class Meta:
        # 指定要序列化的模型
        model = Role
        # 序列化所有字段
        fields = '__all__'

#  """
#     用户信息序列化器
#     用于用户数据的序列化和反序列化
# """
class ProfileSerializer(serializers.ModelSerializer):
    # 用于写入role_id的字段，不参与序列化输出   # 可选的角色查询集        # 关联的字段名            # 允许为空
    role_id = serializers.PrimaryKeyRelatedField(queryset=Role.objects.all(), source='role', allow_null=True, required=False)
    # 嵌套序列化关联的Role对象
    role = RoleSerializer(read_only=True)
    class Meta:
        model = Profile
        fields = '__all__'
        extra_kwargs = {'password': {'write_only': True}}

    # """
    # 预测结果序列化器
    # 用于预测结果的序列化和反序列化
    # """
class predictSerializer(serializers.ModelSerializer):
    class Meta:
        model = predict
        fields = '__all__'# 包含所有字段

