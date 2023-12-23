from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from utils.filters import FILTERS
from flask_apscheduler import APScheduler
from flask_login import LoginManager
from flask_wtf import CSRFProtect

db = SQLAlchemy()
migrate = Migrate()

# 实例化调度器
scheduler = APScheduler()
# 实例化login管理
login_manager = LoginManager()
login_manager.login_view = 'admin.login'
csrf = CSRFProtect()


def blog_init():
    app = Flask(__name__)
    app.config.from_pyfile("settings.py", True)
    for key, value in FILTERS.items():
        app.add_template_filter(value, key)
    # 注册数据库
    db.init_app(app)
    # 注册迁移模型
    migrate.init_app(app, db)
    # 注册调度器
    scheduler.init_app(app)
    # 启动调度器
    scheduler.start()
    # 注册login
    login_manager.init_app(app)
    # 注册CSRF
    csrf.init_app(app)
    # 引入blog视图
    from app.blog import views as blog
    from app.admin import views as admin
    app.register_blueprint(blog.bp)
    app.register_blueprint(admin.bp)
    app.add_url_rule(rule='/', endpoint='index', view_func=blog.index)
    # 好玩的加
    app.add_url_rule(rule='/QingmingRiversideMap', endpoint='QingmingRiversideMap', view_func=blog.Qingming_Riverside_Map)
    # 加載效果
    app.add_url_rule(rule='/loding', endpoint='loding', view_func=blog.loading)
    # 注册模型
    from app.admin import models
    from app.blog import models
    return app

