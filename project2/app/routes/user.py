from flask import Blueprint, render_template, redirect, url_for, request, jsonify, session
from app.services.user_service import UserService
from app import models
from app.extensions import db
from app.routes.auth import login_required, admin_required

user_bp = Blueprint('user', __name__)

@user_bp.route('/users')
@login_required
@admin_required
def user_list():
    """用户列表页面"""
    users = UserService.get_all_users()
    return render_template('user_list.html', users=users)