from flask import Blueprint, render_template, request, jsonify
from app.blog.models import Category, Tag
from start import db

bp = Blueprint("admin", __name__, url_prefix='/kkkk_admins', template_folder='templates', static_folder='static')


@bp.route('/')
def index():
    """
    后台首页
    :return:
    """
    return render_template('admins/index.html')


@bp.route('/post')
def post():
    return render_template("post.html")


@bp.route('/category')
def category():
    """
    分类管理页-首页
    :return:
    """
    return render_template("category.html")


@bp.route('/category_add', methods=['post'])
def category_add():
    """
    分类管理页-添加数据api
    :return:
    """
    category_name = request.form['value']
    category_ = Category.query.filter_by(name=category_name).first()
    if not category_:
        category_obj = Category(name=category_name)
        db.session.add(category_obj)
        db.session.commit()
        return 'success'
    return 'existed'


@bp.route('/category_query')
def category_query():
    """
    分类管理页-查询数据api
    :return:
    """
    page = request.args.get("page", type=int, default=1)
    limit = request.args.get("limit", type=int, default=5)
    category_pg = Category.query.paginate(page=page, per_page=limit)
    category_list = []
    for item in category_pg.items:
        row = {
            'id': item.id,
            'name': item.name,
            'add_time': item.add_time.strftime("%Y-%m-%d"),
            'update_time': item.update_time.strftime("%Y-%m-%d")
        }
        category_list.append(row)

    data = {
        'code': 0,
        'data': category_list,  # 实际数据
        'count': category_pg.total,  # 数据总数
        'msg': ''
    }
    return jsonify(data)


@bp.route('/tags')
def tags():
    """
    标签管理页-首页
    :return:
    """
    return render_template("tags.html")


@bp.route('/tag_add', methods=['post'])
def tag_add():
    """
    标签管理页-增加api
    :return:
    """
    tag_name = request.form['tags']
    tag_color = request.form['colors']
    tag_ = Tag.query.filter_by(name=tag_name).first()
    if not tag_:
        tag_obj = Tag(name=tag_name, color=tag_color)
        db.session.add(tag_obj)
        db.session.commit()
        return 'success'
    return 'existed'


@bp.route('/tags_query')
def tags_query():
    """
    标签管理页-显示api
    :return:
    """
    page = request.args.get("page", type=int, default=1)
    limit = request.args.get("limit", type=int, default=5)
    tags_pg = Tag.query.paginate(page=page, per_page=limit)
    tags_list = []
    for item in tags_pg.items:
        row = {
            'id': item.id,
            'name': item.name,
            'color': item.color,
            'add_time': item.add_time.strftime("%Y-%m-%d"),
            'update_time': item.update_time.strftime("%Y-%m-%d")
        }
        tags_list.append(row)

    data = {
        'code': 0,
        'data': tags_list,  # 实际数据
        'count': tags_pg.total,  # 数据总数
        'msg': ''
    }
    return jsonify(data)

