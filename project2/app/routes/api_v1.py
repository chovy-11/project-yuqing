from flask import Blueprint, jsonify, request, current_app
from app.services.user_service import UserService
from app.routes.auth import login_required, admin_required
from app.spider.baidu_spider import BaiduSpider
import os
import uuid
import logging

api_bp = Blueprint('api', __name__)
user_service = UserService()

# 设置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger('api')


@api_bp.route('/healthcheck', methods=['GET'])
def healthcheck():
    """Health check endpoint to verify API is running."""
    return jsonify({
        'status': 'ok',
        'message': 'API is running successfully'
    }), 200


@api_bp.route('/users', methods=['GET'])
@login_required
@admin_required
def get_users():
    """Get all users."""
    users = user_service.get_all_users()
    return jsonify([user.to_dict() for user in users]), 200


@api_bp.route('/users/<int:user_id>', methods=['GET'])
@login_required
def get_user(user_id):
    """Get a single user by ID."""
    user = user_service.get_user_by_id(user_id)
    if user:
        return jsonify(user.to_dict()), 200
    return jsonify({'error': 'User not found'}), 404


@api_bp.route('/users', methods=['POST'])
@login_required
@admin_required
def create_user():
    """Create a new user."""
    data = request.get_json()
    if not data or 'username' not in data or 'email' not in data:
        return jsonify({'error': 'Missing required fields'}), 400
    
    try:
        user = user_service.create_user(data)
        return jsonify(user.to_dict()), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 400


@api_bp.route('/users/<int:user_id>', methods=['PUT'])
@login_required
@admin_required
def update_user(user_id):
    """Update an existing user."""
    data = request.get_json()
    if not data:
        return jsonify({'error': 'No data provided'}), 400
    
    user = user_service.update_user(user_id, data)
    if user:
        return jsonify(user.to_dict()), 200
    return jsonify({'error': 'User not found'}), 404


@api_bp.route('/users/<int:user_id>', methods=['DELETE'])
@login_required
@admin_required
def delete_user(user_id):
    """Delete a user."""
    if user_service.delete_user(user_id):
        return jsonify({'message': 'User deleted successfully'}), 200
    return jsonify({'error': 'User not found'}), 404


@api_bp.route('/upload/', methods=['POST'])
@login_required
def upload_file():
    """Upload a file."""
    try:
        file = request.files.get('file')
        if not file:
            return jsonify({'success': False, 'message': 'No file provided'}), 400
        
        # 生成唯一文件名
        filename = f"{uuid.uuid4()}_{file.filename}"
        
        # 保存文件到static/uploads目录
        upload_folder = os.path.join(current_app.root_path, 'static', 'uploads')
        os.makedirs(upload_folder, exist_ok=True)
        file_path = os.path.join(upload_folder, filename)
        file.save(file_path)
        
        # 返回文件URL
        file_url = f"/static/uploads/{filename}"
        return jsonify({'success': True, 'message': 'Upload successful', 'data': {'url': file_url}}), 200
    except Exception as e:
        return jsonify({'success': False, 'message': f'Upload failed: {str(e)}'}), 500


@api_bp.route('/search', methods=['POST'])
@login_required
def search():
    """Search the web using Baidu spider."""
    try:
        data = request.get_json()
        if not data or 'keyword' not in data:
            return jsonify({'success': False, 'message': 'Missing required field: keyword'}), 400
        
        keyword = data['keyword']
        page = data.get('page', 1)
        
        logger.info(f"Search request received: keyword='{keyword}', page={page}")
        
        # 创建爬虫实例
        spider = BaiduSpider()
        
        # 执行搜索
        results = spider.search(keyword, page)
        
        return jsonify({
            'success': True,
            'message': 'Search completed',
            'data': {
                'keyword': keyword,
                'page': page,
                'total_results': len(results),
                'results': results
            }
        }), 200
        
    except Exception as e:
        logger.error(f"Search failed: {str(e)}")
        return jsonify({
            'success': False,
            'message': f'Search failed: {str(e)}'
        }), 500
