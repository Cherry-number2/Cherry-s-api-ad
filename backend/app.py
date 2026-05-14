"""Flask 应用主入口"""
from flask import Flask
from flask_cors import CORS
from config import *
from models import db
from routes import api
import logging

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def create_app():
    """创建 Flask 应用"""
    app = Flask(__name__)
    
    # 加载配置
    app.config['SQLALCHEMY_DATABASE_URI'] = SQLALCHEMY_DATABASE_URI
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = SQLALCHEMY_TRACK_MODIFICATIONS
    app.config['SQLALCHEMY_ECHO'] = SQLALCHEMY_ECHO
    app.config['SECRET_KEY'] = SECRET_KEY
    
    # 初始化数据库
    db.init_app(app)
    
    # 配置 CORS
    CORS(app, resources={
        r"/api/*": {
            "origins": CORS_ORIGINS,
            "methods": ["GET", "POST", "PUT", "DELETE", "OPTIONS"],
            "allow_headers": ["Content-Type", "Authorization"]
        }
    })
    
    # 注册蓝图
    app.register_blueprint(api)
    
    # 创建表
    with app.app_context():
        db.create_all()
        logger.info('Database tables created')
    
    return app

if __name__ == '__main__':
    app = create_app()
    logger.info('Starting Flask application...')
    logger.info(f'Database: {SQLALCHEMY_DATABASE_URI}')
    logger.info(f'DEBUG: {DEBUG}')
    app.run(host='0.0.0.0', port=5000, debug=DEBUG)
