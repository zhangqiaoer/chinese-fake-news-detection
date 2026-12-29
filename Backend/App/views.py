"""
Django视图模块
包含所有API视图类和视图函数
"""

import json  # 用于JSON数据处理
from .serializers import *  # 导入所有序列化器
from django.db.models import Q  # 导入Django的查询构建器
from rest_framework import status  # 导入HTTP状态码
from rest_framework import viewsets  # 导入视图集基类
from rest_framework.views import APIView  # 导入API视图基类
from rest_framework.response import Response  # 导入响应类
from rest_framework.generics import GenericAPIView  # 导入通用API视图
from rest_framework.pagination import PageNumberPagination  # 导入分页类
from django.contrib.auth.hashers import check_password, make_password  # 导入密码处理函数

# View（业务逻辑）
# 自定义分页类
#控制数据返回数量，避免一次性返回过多数据
#提供分页导航功能
#允许客户端自定义每页显示数量
#限制最大返回数量，防止资源滥用
class CustomPageNumberPagination(PageNumberPagination):
    page_size = 5# 默认每页显示5条记录
    page_size_query_param = 'page_size'# 允许客户端指定每页显示数量
    max_page_size = 100# 最大每页显示数量


# 用户名检查视图
class CheckUsernameView(APIView):
    def post(self, request):
        username = request.data['username'] # 获取请求中的用户名
        exists = Profile.objects.filter(username=username).exists()# 检查用户名是否存在
        return Response({"massage": exists}, status=status.HTTP_200_OK)# 返回检查结果

# 用户注册视图
class RegisterView(APIView):
    def post(self, request):
        print(request.data)# 打印请求数据（调试用）
        serializer = ProfileSerializer(data=request.data) # 创建序列化器实例
        if serializer.is_valid():
            serializer.validated_data['name'] = serializer.validated_data['username']# 设置用户名为姓名
            password = make_password(serializer.validated_data['password']) # 加密密码
            serializer.validated_data['password'] = password # 更新密码
            user = serializer.save() # 保存用户

            return Response({
                'message': '用户注册成功',
                'user': ProfileSerializer(user).data
            }, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# 用户登录视图
class LoginView(APIView):
    def post(self, request):
        print(request.data)# 打印请求数据（调试用）
        serializer = UserLoginSerializer(data=request.data)# 创建序列化器实例
        if serializer.is_valid():
            username = serializer.validated_data['username']# 获取用户名
            password = serializer.validated_data['password']# 获取密码
            try:
                user = Profile.objects.filter(username=username).first()# 查找用户
                if check_password(password, user.password):# 验证密码
                    file_path = "media/user_info.json"#user_info.json# 用户信息文件路径
                    with open(file_path, 'w', encoding='utf-8') as f:# 打开文件
                        json.dump(ProfileSerializer(user).data, f, ensure_ascii=False, indent=4)# 保存用户信息
                    return Response({
                        'message': '登录成功',
                        'user': ProfileSerializer(user).data
                    }, status=status.HTTP_200_OK)
                else:
                    return Response({'message': '密码错误'}, status=status.HTTP_200_OK)
            except Exception:
                return Response({'message': '用户不存在'}, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_200_OK)

# 设置密码视图
class SettingPasswordView(APIView):
    def post(self, request):
        print(request.data)# 打印请求数据（调试用）
        user = Profile.objects.get(id=request.data['id']) # 获取用户
        print(request.data['oldPassword']) # 打印旧密码（调试用）
        if check_password(request.data['oldPassword'], user.password): # 验证旧密码
            user.password = make_password(request.data['newPassword']) # 加密新密码
            print(make_password(request.data['newPassword']))# 打印加密后的密码（调试用）
            user.save() # 保存用户
            return Response({
                'message': '修改成功',
            }, status=status.HTTP_200_OK)
        else:
            return Response({
                'message': '旧密码错误',
            }, status=status.HTTP_401_UNAUTHORIZED)
# 角色视图集
class RoleViewSet(viewsets.ModelViewSet):
    queryset = Role.objects.all().order_by('id')# 查询集，按ID排序
    serializer_class = RoleSerializer# 序列化器类
    pagination_class = CustomPageNumberPagination# 分页类

# 用户视图集
class ProfileViewSet(viewsets.ModelViewSet):
    queryset = Profile.objects.all().order_by('id')# 查询集，按ID排序
    serializer_class = ProfileSerializer# 序列化器类
    pagination_class = CustomPageNumberPagination# 分页类


    def get_queryset(self):# 重写获取查询集方法
        queryset = super().get_queryset()# 获取基础查询集
        filter_conditions = Q()# 创建查询条件
        for field in ['role_id']:# 遍历可过滤字段
            value = self.request.query_params.get(field)# 获取查询参数
            if value:
                filter_conditions &= Q(**{f"{field}": value})# 添加过滤条件
        return queryset.filter(filter_conditions)# 返回过滤后的查询集

# 预测结果视图集
class predictViewSet(viewsets.ModelViewSet):
    queryset = predict.objects.all().order_by('id')# 查询集，按ID排序
    serializer_class = predictSerializer# 序列化器类
    pagination_class = CustomPageNumberPagination# 分页类


def get_queryset(data, table):
    if data:# 如果有查询条件
        q_objects = Q()# 创建查询对象
        for key, value in data.items():# 遍历查询条件
            q_objects &= Q(**{f'{key}__icontains': value})# 添加模糊查询条件
        queryset = table.objects.filter(q_objects)# 执行查询
    else:
        queryset = table.objects.all()# 获取所有记录
    return queryset

# 搜索视图类
# 角色搜索视图
class RoleSearchView(GenericAPIView):
    pagination_class = CustomPageNumberPagination# 分页类
    serializer_class = RoleSerializer# 序列化器类
    def post(self, request):
        queryset = get_queryset(request.data,Role) # 获取查询集
        page = self.paginate_queryset(queryset)# 分页
        if page is not None:
            # self.get_serializer() 会使用上面定义的 serializer_class
            serializer = self.get_serializer(page, many=True) # 序列化分页数据
            return self.get_paginated_response(serializer.data) # 返回分页响应
        serializer = self.get_serializer(queryset, many=True)# 序列化所有数据
        return Response(serializer.data)# 返回响应

 # """用户搜索视图"""
class ProfileSearchView(GenericAPIView):
    pagination_class = CustomPageNumberPagination# 分页类
    serializer_class = ProfileSerializer# 序列化器类
    def post(self, request):
        queryset = get_queryset(request.data,Profile) # 获取查询集
        page = self.paginate_queryset(queryset)# 分页
        if page is not None:
            serializer = self.get_serializer(page, many=True) # 序列化分页数据
            return self.get_paginated_response(serializer.data)# 返回分页响应
        serializer = self.get_serializer(queryset, many=True)# 序列化所有数据
        return Response(serializer.data)# 返回响应

# """预测结果搜索视图"""
class predictSearchView(GenericAPIView):
    pagination_class = CustomPageNumberPagination
    serializer_class = predictSerializer
    def post(self, request):
        queryset = get_queryset(request.data,predict)
        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)

# 启动Gradio UI的线程
#它创建了一个独立的线程来运行Gradio UI，这样不会阻塞Django的主线程
#如果需要Django和Gradio同时运行，那么这段代码是必要的
import threading
from App.handle.gradio_interface import run_gradio_ui
thread2 = threading.Thread(target=run_gradio_ui)
thread2.daemon = True
thread2.start()