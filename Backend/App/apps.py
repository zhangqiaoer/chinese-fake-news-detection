from django.apps import AppConfig

#应用配置
class AppConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    # BigAutoField 是Django中的一种自增主键字段类型，它是 AutoField 的64位版本
    name = "App"
 # 设置应用的名称，用于Django识别该应用
    # 这个名称在INSTALLED_APPS中使用