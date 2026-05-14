import os

# Flask 配置
DEBUG = True
SECRET_KEY = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')

# 数据库配置
# 修改此处为你的 MySQL 连接信息
DB_USER = os.environ.get('DB_USER', 'root')
DB_PASSWORD = os.environ.get('DB_PASSWORD', '')
DB_HOST = os.environ.get('DB_HOST', 'localhost')
DB_PORT = os.environ.get('DB_PORT', '3306')
DB_NAME = os.environ.get('DB_NAME', 'ad_system')

SQLALCHEMY_DATABASE_URI = f'mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}'
SQLALCHEMY_TRACK_MODIFICATIONS = False
SQLALCHEMY_ECHO = DEBUG

# 排序算法权重
BUDGET_WEIGHT = 0.6          # 广告预算权重
CONVERSION_WEIGHT = 0.4      # 转化率权重

# 最大预算（用于标准化排序分数）
MAX_BUDGET = 10000

# Flask-CORS 配置
CORS_ORIGINS = [
    'http://localhost:3000',
    'http://127.0.0.1:3000',
]

# 分页配置
DEFAULT_PAGE_SIZE = 20
MAX_PAGE_SIZE = 100
