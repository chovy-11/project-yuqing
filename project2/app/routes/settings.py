from flask import Blueprint, render_template, redirect, url_for, request, jsonify, session
from app.services.system_setting_service import SystemSettingService
from app.routes.auth import login_required, admin_required

settings_bp = Blueprint('settings', __name__)
setting_service = SystemSettingService()

@settings_bp.route('/settings')
@login_required
@admin_required
def system_settings():
    """系统设置页面"""
    return render_template('system_settings.html')

@settings_bp.route('/api/v1/system/settings', methods=['PUT'])
@login_required
@admin_required
def save_settings():
    """保存系统设置"""
    try:
        data = request.get_json()
        app_name = data.get('app_name')
        logo_url = data.get('logo_url')
        
        # 保存应用名称
        if app_name:
            setting_service.update_setting('app_name', app_name, '应用名称')
        
        # 保存LOGO URL
        if logo_url:
            setting_service.update_setting('app_logo', logo_url, '应用LOGO')
        
        return jsonify({'success': True, 'message': '保存成功'})
    except Exception as e:
        return jsonify({'success': False, 'message': f'保存失败: {str(e)}'})
