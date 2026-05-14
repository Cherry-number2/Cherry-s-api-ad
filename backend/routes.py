"""API 路由模块"""
from flask import Blueprint, request, jsonify
from sqlalchemy import desc, asc
from models import db, Merchant, Product, Advertisement, ProductClick, Purchase
from algorithms import calculate_ranking_score, rank_products, get_product_ranking_details
from config import DEFAULT_PAGE_SIZE, MAX_PAGE_SIZE
from datetime import datetime

api = Blueprint('api', __name__, url_prefix='/api')

# ==================== 商家 API ====================

@api.route('/merchants', methods=['GET'])
def get_merchants():
    """获取所有商家"""
    merchants = Merchant.query.all()
    return jsonify({
        'success': True,
        'data': [m.to_dict() for m in merchants]
    })

@api.route('/merchants', methods=['POST'])
def create_merchant():
    """创建商家"""
    data = request.get_json()
    
    if not data or 'name' not in data:
        return jsonify({'success': False, 'message': 'Missing required field: name'}), 400
    
    merchant = Merchant(
        name=data['name'],
        contact=data.get('contact')
    )
    
    db.session.add(merchant)
    db.session.commit()
    
    return jsonify({
        'success': True,
        'message': 'Merchant created',
        'data': merchant.to_dict()
    }), 201

# ==================== 商品 API ====================

@api.route('/products', methods=['GET'])
def get_products():
    """获取所有商品"""
    page = request.args.get('page', 1, type=int)
    limit = request.args.get('limit', DEFAULT_PAGE_SIZE, type=int)
    limit = min(limit, MAX_PAGE_SIZE)
    
    pagination = Product.query.paginate(page=page, per_page=limit)
    
    return jsonify({
        'success': True,
        'data': [p.to_dict() for p in pagination.items],
        'pagination': {
            'page': page,
            'limit': limit,
            'total': pagination.total,
            'pages': pagination.pages
        }
    })

@api.route('/products/search', methods=['GET'])
def search_products():
    """
    搜索商品（带智能排序）
    
    Query Parameters:
    - keyword: 搜索关键词
    - page: 页码（默认 1）
    - limit: 每页数量（默认 20）
    - sort: 排序方式（'rank' 默认, 'price_asc', 'price_desc', 'clicks', 'purchases'）
    """
    keyword = request.args.get('keyword', '', type=str).strip()
    page = request.args.get('page', 1, type=int)
    limit = request.args.get('limit', DEFAULT_PAGE_SIZE, type=int)
    sort = request.args.get('sort', 'rank', type=str)
    limit = min(limit, MAX_PAGE_SIZE)
    
    # 基础查询
    query = Product.query
    
    # 关键词搜索
    if keyword:
        query = query.filter(
            db.or_(
                Product.name.ilike(f'%{keyword}%'),
                Product.description.ilike(f'%{keyword}%')
            )
        )
    
    # 获取查询结果
    products = query.all()
    
    # 如果是默认排序（基于算法），则进行排序
    if sort == 'rank':
        # 获取所有广告信息
        advertisements = Advertisement.query.filter_by(status='active').all()
        ads_map = {ad.product_id: ad for ad in advertisements}
        
        # 使用排序算法
        ranked_products = rank_products(products, ads_map)
        products = [p for p, _ in ranked_products]
    elif sort == 'price_asc':
        products.sort(key=lambda p: p.price)
    elif sort == 'price_desc':
        products.sort(key=lambda p: p.price, reverse=True)
    elif sort == 'clicks':
        products.sort(key=lambda p: p.total_clicks, reverse=True)
    elif sort == 'purchases':
        products.sort(key=lambda p: p.total_purchases, reverse=True)
    
    # 分页
    total = len(products)
    start = (page - 1) * limit
    end = start + limit
    paginated_products = products[start:end]
    
    return jsonify({
        'success': True,
        'data': [p.to_dict() for p in paginated_products],
        'pagination': {
            'page': page,
            'limit': limit,
            'total': total,
            'pages': (total + limit - 1) // limit
        },
        'search': {
            'keyword': keyword,
            'sort': sort
        }
    })

@api.route('/products/recommended', methods=['GET'])
def get_recommended_products():
    """
    获取推荐商品
    基于点击量和购买量的推荐
    """
    limit = request.args.get('limit', 10, type=int)
    limit = min(limit, MAX_PAGE_SIZE)
    
    # 按总点击数降序排列
    products = Product.query.order_by(
        desc(Product.total_clicks)
    ).limit(limit).all()
    
    return jsonify({
        'success': True,
        'data': [p.to_dict() for p in products]
    })

@api.route('/products', methods=['POST'])
def create_product():
    """创建商品"""
    data = request.get_json()
    
    if not data or 'merchant_id' not in data or 'name' not in data or 'price' not in data:
        return jsonify({'success': False, 'message': 'Missing required fields'}), 400
    
    # 检查商家是否存在
    merchant = Merchant.query.get(data['merchant_id'])
    if not merchant:
        return jsonify({'success': False, 'message': 'Merchant not found'}), 404
    
    product = Product(
        merchant_id=data['merchant_id'],
        name=data['name'],
        price=data['price'],
        image_url=data.get('image_url'),
        description=data.get('description')
    )
    
    db.session.add(product)
    db.session.commit()
    
    return jsonify({
        'success': True,
        'message': 'Product created',
        'data': product.to_dict()
    }), 201

@api.route('/products/<int:product_id>', methods=['GET'])
def get_product(product_id):
    """获取单个商品"""
    product = Product.query.get(product_id)
    
    if not product:
        return jsonify({'success': False, 'message': 'Product not found'}), 404
    
    # 获取该商品的广告信息
    advertisement = Advertisement.query.filter_by(product_id=product_id, status='active').first()
    
    # 获取排序详情
    ranking_details = get_product_ranking_details(product, advertisement)
    
    return jsonify({
        'success': True,
        'data': product.to_dict(include_merchant=True),
        'ranking_details': ranking_details
    })

# ==================== 点击记录 API ====================

@api.route('/products/<int:product_id>/click', methods=['POST'])
def record_click(product_id):
    """记录商品点击"""
    product = Product.query.get(product_id)
    
    if not product:
        return jsonify({'success': False, 'message': 'Product not found'}), 404
    
    data = request.get_json() or {}
    
    click = ProductClick(
        product_id=product_id,
        user_id=data.get('user_id'),
        ip_address=request.remote_addr
    )
    
    product.total_clicks += 1
    
    db.session.add(click)
    db.session.commit()
    
    return jsonify({
        'success': True,
        'message': 'Click recorded',
        'data': click.to_dict()
    })

# ==================== 购买记录 API ====================

@api.route('/products/<int:product_id>/purchase', methods=['POST'])
def record_purchase(product_id):
    """记录商品购买"""
    product = Product.query.get(product_id)
    
    if not product:
        return jsonify({'success': False, 'message': 'Product not found'}), 404
    
    data = request.get_json()
    
    if not data or 'amount' not in data:
        return jsonify({'success': False, 'message': 'Missing required field: amount'}), 400
    
    purchase = Purchase(
        product_id=product_id,
        user_id=data.get('user_id'),
        amount=data['amount'],
        quantity=data.get('quantity', 1)
    )
    
    product.total_purchases += 1
    
    db.session.add(purchase)
    db.session.commit()
    
    return jsonify({
        'success': True,
        'message': 'Purchase recorded',
        'data': purchase.to_dict()
    })

# ==================== 广告投放 API ====================

@api.route('/advertisements', methods=['GET'])
def get_advertisements():
    """获取所有广告投放"""
    page = request.args.get('page', 1, type=int)
    limit = request.args.get('limit', DEFAULT_PAGE_SIZE, type=int)
    limit = min(limit, MAX_PAGE_SIZE)
    
    pagination = Advertisement.query.paginate(page=page, per_page=limit)
    
    return jsonify({
        'success': True,
        'data': [ad.to_dict() for ad in pagination.items],
        'pagination': {
            'page': page,
            'limit': limit,
            'total': pagination.total,
            'pages': pagination.pages
        }
    })

@api.route('/advertisements', methods=['POST'])
def create_advertisement():
    """创建广告投放"""
    data = request.get_json()
    
    if not data or 'merchant_id' not in data or 'product_id' not in data or 'budget' not in data:
        return jsonify({'success': False, 'message': 'Missing required fields'}), 400
    
    # 检查商家和商品是否存在
    merchant = Merchant.query.get(data['merchant_id'])
    product = Product.query.get(data['product_id'])
    
    if not merchant:
        return jsonify({'success': False, 'message': 'Merchant not found'}), 404
    if not product:
        return jsonify({'success': False, 'message': 'Product not found'}), 404
    
    advertisement = Advertisement(
        merchant_id=data['merchant_id'],
        product_id=data['product_id'],
        budget=data['budget'],
        status=data.get('status', 'active'),
        end_date=data.get('end_date')
    )
    
    db.session.add(advertisement)
    db.session.commit()
    
    return jsonify({
        'success': True,
        'message': 'Advertisement created',
        'data': advertisement.to_dict()
    }), 201

@api.route('/advertisements/<int:ad_id>', methods=['GET'])
def get_advertisement(ad_id):
    """获取单个广告投放"""
    advertisement = Advertisement.query.get(ad_id)
    
    if not advertisement:
        return jsonify({'success': False, 'message': 'Advertisement not found'}), 404
    
    return jsonify({
        'success': True,
        'data': advertisement.to_dict(include_product=True)
    })

@api.route('/advertisements/<int:ad_id>', methods=['PUT'])
def update_advertisement(ad_id):
    """更新广告投放"""
    advertisement = Advertisement.query.get(ad_id)
    
    if not advertisement:
        return jsonify({'success': False, 'message': 'Advertisement not found'}), 404
    
    data = request.get_json()
    
    if 'budget' in data:
        advertisement.budget = data['budget']
    if 'spent' in data:
        advertisement.spent = data['spent']
    if 'status' in data:
        advertisement.status = data['status']
    if 'end_date' in data:
        advertisement.end_date = data['end_date']
    
    db.session.commit()
    
    return jsonify({
        'success': True,
        'message': 'Advertisement updated',
        'data': advertisement.to_dict()
    })

# ==================== 统计 API ====================

@api.route('/statistics/product/<int:product_id>', methods=['GET'])
def get_product_statistics(product_id):
    """获取商品统计信息"""
    product = Product.query.get(product_id)
    
    if not product:
        return jsonify({'success': False, 'message': 'Product not found'}), 404
    
    # 获��广告信息
    advertisement = Advertisement.query.filter_by(product_id=product_id, status='active').first()
    
    # 获取排序详情
    ranking_details = get_product_ranking_details(product, advertisement)
    
    return jsonify({
        'success': True,
        'data': {
            'product': product.to_dict(),
            'ranking_details': ranking_details,
            'conversion_rate': round(product.get_conversion_rate(), 4)
        }
    })

@api.route('/statistics/rankings', methods=['GET'])
def get_rankings():
    """
    获取商品排名
    按排序算法计算的分数排序
    """
    limit = request.args.get('limit', 20, type=int)
    limit = min(limit, MAX_PAGE_SIZE)
    
    # 获取所有商品
    products = Product.query.all()
    
    # 获取所有广告
    advertisements = Advertisement.query.filter_by(status='active').all()
    ads_map = {ad.product_id: ad for ad in advertisements}
    
    # 排序
    ranked_products = rank_products(products, ads_map)
    
    # 返回排名信息
    rankings = []
    for idx, (product, score) in enumerate(ranked_products[:limit], 1):
        advertisement = ads_map.get(product.id)
        ranking_details = get_product_ranking_details(product, advertisement)
        ranking_details['rank'] = idx
        ranking_details['ranking_score'] = round(score, 4)
        rankings.append(ranking_details)
    
    return jsonify({
        'success': True,
        'data': rankings
    })

# ==================== 健康检查 ====================

@api.route('/health', methods=['GET'])
def health_check():
    """健康检查"""
    return jsonify({
        'success': True,
        'message': 'API is healthy',
        'timestamp': datetime.utcnow().isoformat()
    })
