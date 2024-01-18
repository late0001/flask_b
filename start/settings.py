from pathlib import Path
from utils.timed_task import my_job

"""项目配置"""
# 开启调试
DEBUG = True

SQLALCHEMY_DATABASE_URI = 'mysql://root:wk201825@127.0.0.1:3306/blog_db?charset=utf8mb4'
# SQLALCHEMY_DATABASE_URI = 'mysql://root:wk2018250.@127.0.0.1:3306/blog_db?charset=utf8mb4'

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = '25037898'

# APScheduler会识别JOBS，一个dict为一个任务，func为任务执行的函数，定时的方式时间定义在trigger中，以下为3秒一次
JOBS = [
    {
        'id': 'task1',  # 任务id
        'func': my_job,  # 任务执行程序
        'args': None,  # 执行程序参数
        'trigger': {
            'type': 'cron',
            'second': '0',
            'minute': '30',
            'hour': '0'
        }
    }
]

# 设置时区，时区不一致会导致定时任务的时间错误
SCHEDULER_TIMEZONE = 'Asia/Shanghai'
# 开启API功能，这样才可以用api的方式去查看定时任务
# SCHEDULER_API_ENABLED = True
# api前缀（默认是/scheduler）
# SCHEDULER_API_PREFIX = '/scheduler'
