from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from utils.filters import FILTERS
db = SQLAlchemy()
migrate = Migrate()


def blog_init():
    app = Flask(__name__)
    app.config.from_pyfile("settings.py", True)
    for key, value in FILTERS.items():
        app.add_template_filter(value, key)
    # 注册数据库
    db.init_app(app)
    # 注册迁移模型
    migrate.init_app(app, db)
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

