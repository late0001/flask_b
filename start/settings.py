from pathlib import Path

"""项目配置"""
# 开启调试
DEBUG = True

SQLALCHEMY_DATABASE_URI = 'mysql://root:wk201825@127.0.0.1:3306/blog_db?charset=utf8mb4'

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = '25037898'
