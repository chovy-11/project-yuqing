from flask import Blueprint, render_template, redirect, url_for, request, flash, session
from app.models import User
from app.extensions import db
from functools import wraps

auth_bp = Blueprint('auth', __name__)

def login_required(f):
    """登录保护装饰器"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated_function

def admin_required(f):
    """管理员权限装饰器"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if session.get('role') != 'admin':
            return redirect(url_for('main.index'))
        return f(*args, **kwargs)
    return decorated_function

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    """用户登录页面"""
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        user = User.query.filter_by(username=username).first()
        
        if user and user.check_password(password):
            # 登录成功，保存用户信息到session
            session['user_id'] = user.id
            session['username'] = user.username
            session['role'] = 'admin' if user.is_admin else 'user'
            
            # 重定向到首页
            return redirect(url_for('main.index'))
        else:
            # 登录失败，显示错误信息
            flash('用户名或密码错误')
    
    return render_template('login.html')

@auth_bp.route('/logout')
def logout():
    """用户退出登录"""
    # 清除session中的用户信息
    session.pop('user_id', None)
    session.pop('username', None)
    session.pop('role', None)
    
    # 重定向到登录页面
    return redirect(url_for('auth.login'))
