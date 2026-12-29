"""
初始化数据库默认数据
包括：
1. 创建默认角色
2. 创建管理员和普通用户
3. 创建用户配置文件
4. 创建测试数据
"""

from datetime import datetime
import csv
import subprocess
import sqlite3
def initialize_data():
    conn = sqlite3.connect('db.sqlite3')
    cursor = conn.cursor()

    # 初始化 Role 表默认数据
    cursor.executemany(
        'INSERT INTO Role (role_name) VALUES (?)',
        [
            ('用户',),
        ]
    )

    # 初始化 Profile 表默认数据
    cursor.executemany(
        'INSERT INTO Profile (username, name, gender, phone, email, role_id, dept, avatar, password) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)',
        [
            ('admin', '小王', '男', '13333333333', '1333333@qq.com', None, '学校', 'avatars/default.png', 'pbkdf2_sha256$720000$QjNMoyOKbcqrdfPk6ltxIZ$paQpZQieBWcUvXvtJa08N/8uUdwYXVGPo/NOfJhvTm8=',),
            ('user', '王00', '男', '10000000000', '1000000@qq.com', 1, '学校', 'avatars/default.png', 'pbkdf2_sha256$720000$QjNMoyOKbcqrdfPk6ltxIZ$paQpZQieBWcUvXvtJa08N/8uUdwYXVGPo/NOfJhvTm8=',),
        ]
    )

    # 初始化 predict 表测试数据
    cursor.execute("INSERT INTO `predict` (input, output) VALUES ('输入内容1', '输出结果1')")

    conn.commit()
    conn.close()

    print('初始化数据完成!')


    # """
    # 初始化Django应用
    # 包括：
    # 1. 执行数据库迁移
    # 2. 初始化数据
    # 3. 启动开发服务器
    # """

def initialize_django_app():
    # 执行迁移
    subprocess.run(['python', 'manage.py', 'makemigrations', 'App'])
    subprocess.run(['python', 'manage.py', 'migrate'])

    # 初始化数据
    initialize_data()

    # 启动服务器
    subprocess.run(['python', 'manage.py', 'runserver'])

if __name__ == '__main__':
    initialize_django_app()