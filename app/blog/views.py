from flask import Blueprint, render_template
from .models import Post

bp = Blueprint("blog", __name__, url_prefix='/blog', template_folder='templates', static_folder='static')


def index():
    post = Post.query.get(1)
    # print(post.__dict__)
    return render_template("index.html", **locals())

def Qingming_Riverside_Map():
    return render_template("QingmingRiversideMap.html")

def loading():
    return render_template("jiazai.html")
