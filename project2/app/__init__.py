import os
from flask import Flask
from app.config import Config
from app.extensions import db, migrate, bcrypt


def create_app(config_class=Config):
    # 显式设置模板目录和静态文件目录路径
    app = Flask(__name__, 
                template_folder=os.path.abspath('templates'),
                static_folder=os.path.abspath('static'))
    app.config.from_object(config_class)
    
    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)
    bcrypt.init_app(app)
    
    # Register blueprints
    from app.routes.auth import auth_bp
    app.register_blueprint(auth_bp)
    
    from app.routes.main import main_bp
    app.register_blueprint(main_bp)
    
    from app.routes.user import user_bp
    app.register_blueprint(user_bp)
    
    from app.routes.settings import settings_bp
    app.register_blueprint(settings_bp)
    
    from app.routes.api_v1 import api_bp
    app.register_blueprint(api_bp, url_prefix='/api/v1')
    
    return app
