from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Merchant(db.Model):
    """商家模型"""
    __tablename__ = 'merchants'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False, unique=True)
    contact = db.Column(db.String(255))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # 关系
    products = db.relationship('Product', backref='merchant', lazy=True, cascade='all, delete-orphan')
    advertisements = db.relationship('Advertisement', backref='merchant', lazy=True, cascade='all, delete-orphan')
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'contact': self.contact,
            'created_at': self.created_at.isoformat()
        }

class Product(db.Model):
    """商品模型"""
    __tablename__ = 'products'
    
    id = db.Column(db.Integer, primary_key=True)
    merchant_id = db.Column(db.Integer, db.ForeignKey('merchants.id'), nullable=False)
    name = db.Column(db.String(255), nullable=False)
    price = db.Column(db.Float, nullable=False)
    image_url = db.Column(db.String(512))
    description = db.Column(db.Text)
    total_clicks = db.Column(db.Integer, default=0)
    total_purchases = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # 关系
    advertisements = db.relationship('Advertisement', backref='product', lazy=True, cascade='all, delete-orphan')
    clicks = db.relationship('ProductClick', backref='product', lazy=True, cascade='all, delete-orphan')
    purchases = db.relationship('Purchase', backref='product', lazy=True, cascade='all, delete-orphan')
    
    def to_dict(self, include_merchant=False):
        data = {
            'id': self.id,
            'merchant_id': self.merchant_id,
            'name': self.name,
            'price': self.price,
            'image_url': self.image_url,
            'description': self.description,
            'total_clicks': self.total_clicks,
            'total_purchases': self.total_purchases,
            'created_at': self.created_at.isoformat()
        }
        if include_merchant:
            data['merchant'] = self.merchant.to_dict()
        return data
    
    def get_conversion_rate(self):
        """获取转化率"""
        if self.total_clicks == 0:
            return 0
        return self.total_purchases / self.total_clicks

class Advertisement(db.Model):
    """广告投放模型"""
    __tablename__ = 'advertisements'
    
    id = db.Column(db.Integer, primary_key=True)
    merchant_id = db.Column(db.Integer, db.ForeignKey('merchants.id'), nullable=False)
    product_id = db.Column(db.Integer, db.ForeignKey('products.id'), nullable=False)
    budget = db.Column(db.Float, nullable=False)  # 总预算
    spent = db.Column(db.Float, default=0)  # 已花费
    status = db.Column(db.String(50), default='active')  # 'active', 'paused', 'finished'
    start_date = db.Column(db.DateTime, default=datetime.utcnow)
    end_date = db.Column(db.DateTime)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self, include_product=False):
        data = {
            'id': self.id,
            'merchant_id': self.merchant_id,
            'product_id': self.product_id,
            'budget': self.budget,
            'spent': self.spent,
            'status': self.status,
            'start_date': self.start_date.isoformat(),
            'end_date': self.end_date.isoformat() if self.end_date else None,
            'created_at': self.created_at.isoformat()
        }
        if include_product:
            data['product'] = self.product.to_dict()
        return data
    
    def get_spending_rate(self):
        """获取花费占比"""
        if self.budget == 0:
            return 0
        return self.spent / self.budget

class ProductClick(db.Model):
    """点击记录模型"""
    __tablename__ = 'product_clicks'
    
    id = db.Column(db.Integer, primary_key=True)
    product_id = db.Column(db.Integer, db.ForeignKey('products.id'), nullable=False)
    user_id = db.Column(db.String(255))  # 用户 ID（可选）
    ip_address = db.Column(db.String(45))  # IP 地址
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'product_id': self.product_id,
            'user_id': self.user_id,
            'ip_address': self.ip_address,
            'timestamp': self.timestamp.isoformat()
        }

class Purchase(db.Model):
    """购买记录模型"""
    __tablename__ = 'purchases'
    
    id = db.Column(db.Integer, primary_key=True)
    product_id = db.Column(db.Integer, db.ForeignKey('products.id'), nullable=False)
    user_id = db.Column(db.String(255))  # 用户 ID（可选）
    amount = db.Column(db.Float, nullable=False)  # 购买金额
    quantity = db.Column(db.Integer, default=1)  # 购买数量
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'product_id': self.product_id,
            'user_id': self.user_id,
            'amount': self.amount,
            'quantity': self.quantity,
            'timestamp': self.timestamp.isoformat()
        }
