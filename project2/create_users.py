import sys
import os
sys.path.append(os.path.abspath('.'))

from app import create_app
from app.models import User
from app.extensions import db

app = create_app()

with app.app_context():
    # 检查是否已经存在管理员用户
    admin = User.query.filter_by(username='admin').first()
    if not admin:
        # 创建管理员用户
        admin = User(
            username='admin',
            email='admin@example.com',
            is_admin=True
        )
        admin.set_password('admin123')  # 设置密码为admin123
        db.session.add(admin)
        db.session.commit()
        print('管理员用户创建成功！用户名：admin，密码：admin123')
    else:
        print('管理员用户已存在！')
        
    # 检查是否已经存在普通用户
    user = User.query.filter_by(username='user').first()
    if not user:
        # 创建普通用户
        user = User(
            username='user',
            email='user@example.com',
            is_admin=False
        )
        user.set_password('user123')  # 设置密码为user123
        db.session.add(user)
        db.session.commit()
        print('普通用户创建成功！用户名：user，密码：user123')
    else:
        print('普通用户已存在！')