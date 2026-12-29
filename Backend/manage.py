#!/usr/bin/env python
"""
 执行Django管理任务的主函数
 设置Django环境并执行命令行参数指定的任务
 """
import os
import sys


def main():
     # 设置默认的Django设置模块
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "Backend.settings")
    try:
        # 导入Django命令行执行器
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            # 如果导入失败，提示可能的错误原因
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
     # 执行命令行参数指定的任务
    execute_from_command_line(sys.argv)


if __name__ == "__main__":
    # 当脚本直接运行时执行main函数
    main()
