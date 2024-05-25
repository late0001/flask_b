from flask import Blueprint, render_template, request, jsonify
from sqlalchemy import or_,text

from start import db, csrf
from .models import Post, Tag, Category, Comment, Message, Note
from .static.ip2region import search_with_file
from ..admin.models import BlogInfo

bp = Blueprint("blog", __name__, url_prefix='/blog', template_folder='templates', static_folder='static')


@bp.route('/page/<int:curr>')
def index(curr=1):
    post = Post.query.get(1)
    # ---------------------------------
    tag_list = Tag.query.all()
    category_list = Category.query.all()
    new_post = Post.query.order_by(Post.id.desc()).paginate(page=1, per_page=5)
    # ---------------------------------
    post_pg = Post.query.paginate(page=curr, per_page=5)
    count = post_pg.total
    print(tag_list)
    # print(post.__dict__)
    return render_template("index.html", **locals())


def Qingming_Riverside_Map():
    return render_template("QingmingRiversideMap.html")


def loading():
    return render_template("jiazai.html")


def get_replies(comment_id, reply_target_name=None):
    # 获取特定评论的所有子评论
    replies = Comment.query.filter_by(replied_id=comment_id).order_by(Comment.add_time).all()

    # 递归处理子评论的子评论
    reply_data = []
    for reply in replies:
        reply_data.append({
            'id': reply.id,
            'content': reply.content,
            'visitor_name': reply.visitor_name,
            'add_time': reply.add_time,
            'visitor_address': reply.visitor_address,
            'reply_target_name': reply_target_name,
        })
        reply_data.extend(get_replies(reply.id, reply.visitor_name))
    return reply_data


@bp.route('/post/<post_id>')
def post(post_id):
    post = Post.query.get(post_id)

    # ------------侧边数据---------------
    tag_list = Tag.query.all()
    category_list = Category.query.all()
    new_post = Post.query.order_by(Post.id.desc()).paginate(page=1, per_page=5)
    # ----------------------------------

    tag_list = Tag.query.all()
    if post is None:
        return render_template('error.html')
    post.read_count += 1
    db.session.commit()
    prev_post = Post.query.filter(Post.id < post.id).order_by(Post.id.desc()).first()
    next_post = Post.query.filter(Post.id > post.id).first()
    prev_post = prev_post if prev_post else None
    next_post = next_post if next_post else None
    main_comments = Comment.query.filter_by(post_id=post_id, replied_id=None).order_by(Comment.add_time.desc()).all()
    all_comments = []
    for main_comment in main_comments:
        replies = get_replies(comment_id=main_comment.id)
        # 时间降序
        replies = sorted(replies, key=lambda x: x['add_time'], reverse=True)
        comment_data = {
            'id': main_comment.id,
            'content': main_comment.content,
            'visitor_name': main_comment.visitor_name,
            'visitor_address': main_comment.visitor_address,
            'add_time': main_comment.add_time,
            'replies': replies
        }
        all_comments.append(comment_data)

    print(all_comments)
    return render_template('post.html', **locals())


@bp.route('/post_query')
def post_query():
    page = request.args.get('page', type=int, default=1)  # 当前页
    limit = request.args.get('limit', type=int, default=10)  # 一页条数
    post_pg = Post.query.order_by(Post.id.desc()).paginate(page=page, per_page=limit)

    post_list = []
    for item in post_pg.items:
        row = {
            'id': item.id,
            'title': item.title,
            'read_count': item.read_count,
            'category': item.category.name,
            'add_time': item.add_time.strftime("%Y-%m-%d"),
            'upd_time': item.update_time.strftime("%Y-%m-%d")
        }
        post_list.append(row)

    data = {
        'code': 0,
        'data': post_list,  # 实际数据
        'count': post_pg.total,  # 数据总数
        'msg': ''
    }
    return jsonify(data)


@csrf.exempt
@bp.route('/comment_add', methods=['post'])
def comment_add():
    """
    添加评论
    :return:
    """
    form_data = request.form
    visitor_ip = request.remote_addr
    visitor_address = search_with_file(visitor_ip)
    comment = Comment(
        content=form_data['comment'],
        visitor_name=form_data['name'],
        visitor_email=form_data['email'],
        visitor_ip=visitor_ip,
        visitor_address=visitor_address,
        post_id=form_data['post_id']
    )
    db.session.add(comment)
    db.session.commit()
    return 'success'


@csrf.exempt
@bp.route('/comment_reply', methods=['post'])
def comment_reply():
    """
    评论回复-API
    :return:
    """
    """
        添加评论
        :return:
        """
    form_data = request.form
    visitor_ip = request.remote_addr
    visitor_address = search_with_file(visitor_ip)
    comment = Comment(
        content=form_data['comment'],
        visitor_name=form_data['name'],
        visitor_email=form_data['email'],
        visitor_ip=visitor_ip,
        visitor_address=visitor_address,
        post_id=form_data['post_id'],
        replied_id=form_data['replied_id']
    )
    db.session.add(comment)
    db.session.commit()
    return 'success'


@bp.route('/record')
def record():
    """
    归档页面
    :return:
    """
    posts = Post.query.filter_by(draft_flag=False).order_by(Post.add_time.desc()).all()
    # ------------侧边数据---------------
    tag_list = Tag.query.all()
    category_list = Category.query.all()
    new_post = Post.query.order_by(Post.id.desc()).paginate(page=1, per_page=5)
    # ----------------------------------
    record_list = {}
    for post in posts:
        date = str(post.add_time.strftime("%Y-%m"))
        record_list.setdefault(date, []).append(post)

    return render_template('record.html', **locals())


@bp.route('/note/<int:curr>')
@bp.route('/note')
def note(curr=1):
    """
    笔记页面
    :return:
    """
    page = request.args.get('page', type=int, default=1)  # 当前页
    limit = request.args.get('limit', type=int, default=10)  # 一页条数
    note_pg = Note.query.paginate(page=curr, per_page=limit)
    count = note_pg.total
    current_route = 'note'
    # ------------侧边数据---------------
    tag_list = Tag.query.all()
    category_list = Category.query.all()
    new_post = Post.query.order_by(Post.id.desc()).paginate(page=1, per_page=5)
    # ----------------------------------
    return render_template('note.html', **locals())


@bp.route('/message')
def message():
    """
    留言页面
    :return:
    """
    messages = Message.query.order_by(Message.add_time.desc()).all()
    return render_template('message.html', **locals())


@csrf.exempt
@bp.route('/message_add', methods=['post'])
def message_add():
    form_data = request.form
    visitor_ip = request.remote_addr
    visitor_address = search_with_file(visitor_ip)
    message = Message(
        content=form_data['comment'],
        visitor_name=form_data['name'],
        visitor_email=form_data['email'],
        visitor_ip=visitor_ip,
        visitor_address=visitor_address,
    )
    db.session.add(message)
    db.session.commit()
    return 'success'


@bp.route('/about')
def about():
    """
    关于页面
    :return:
    """
    blog_info = BlogInfo.query.first()
    aboue_me = blog_info.about_me_html
    return render_template('about.html', **locals())


@bp.route('/post_search')
@bp.route('/note_search')
def search():
    """
    文章搜索API
    :return:
    """
    page = request.args.get('page', type=int, default=1)
    limit = request.args.get('limit', type=int, default=5)
    word = request.args.get('word')
    current_route = request.url_rule.rule.split('/')[-1].split('_')[0]
    if current_route == 'note':
        base_query = Note.query.filter(or_(Note.title.ilike(f"%{word}%"), Note.content_md.ilike(f"%{word}%")))
    else:
        base_query = Post.query.filter(or_(Post.title.ilike(f"%{word}%"), Post.content_md.ilike(f"%{word}%")))

    post_pg = base_query.paginate(page=page, per_page=limit)
    count = post_pg.total
    # ------------侧边数据---------------
    tag_list = Tag.query.all()
    category_list = Category.query.all()
    new_post = Post.query.order_by(Post.id.desc()).paginate(page=1, per_page=5)
    # ----------------------------------
    return render_template('search.html', **locals())


@bp.route("/category/<categorys_id>")
def category(categorys_id):
    """
    文章分类详情
    :param categorys_id:
    :return:
    """
    category_post = Post.query.filter(Post.category_id == categorys_id).all()

    # ------------侧边数据---------------
    tag_list = Tag.query.all()
    category_list = Category.query.all()
    new_post = Post.query.order_by(Post.id.desc()).paginate(page=1, per_page=5)
    # ----------------------------------
    return render_template("category_posts.html", **locals())


@bp.route("/tagss/<tag_id>")
def tagss(tag_id):
    tags = Tag.query.get(tag_id).posts
    print(tags)
    # ------------侧边数据---------------
    tag_list = Tag.query.all()
    category_list = Category.query.all()
    new_post = Post.query.order_by(Post.id.desc()).paginate(page=1, per_page=5)
    # ----------------------------------
    return render_template("Label_details.html",**locals())

