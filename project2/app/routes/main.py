from flask import Blueprint, render_template, redirect, url_for, session
from functools import wraps

main_bp = Blueprint('main', __name__)

def login_required(f):
    """登录保护装饰器"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated_function

@main_bp.route('/')
@login_required
def index():
    """首页路由"""
    return render_template('index.html')

@main_bp.route('/baidu_search')
@login_required
def baidu_search():
    return render_template('baidu_search.html')