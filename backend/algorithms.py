"""排序算法模块"""
from config import BUDGET_WEIGHT, CONVERSION_WEIGHT, MAX_BUDGET

def calculate_ranking_score(product, advertisement=None):
    """
    计算商品的排序分数
    
    排序公式：
    排序分 = (已投放预算 / 最大预算) × 60% + 转化率 × 40%
    
    Args:
        product: Product 对象
        advertisement: Advertisement 对象（可选）
    
    Returns:
        float: 排序分数（0-1 之间）
    
    Examples:
        >>> score = calculate_ranking_score(product, advertisement)
        >>> # score 在 0-1 之间，值越大排序越靠前
    """
    
    # 计算预算因子（0-1）
    if advertisement:
        # 标准化预算：已投放预算 / 最大预算
        budget_factor = min(advertisement.spent / MAX_BUDGET, 1.0)
    else:
        budget_factor = 0
    
    # 计算转化率因子（0-1）
    conversion_rate = product.get_conversion_rate()
    
    # 计算最终排序分数
    ranking_score = (
        budget_factor * BUDGET_WEIGHT +
        conversion_rate * CONVERSION_WEIGHT
    )
    
    return ranking_score

def rank_products(products, advertisements_map=None):
    """
    对商品列表进行排序
    
    Args:
        products: Product 对象列表
        advertisements_map: dict，{product_id: Advertisement 对象}
    
    Returns:
        list: 按排序分数降序排列的 (product, score) 元组列表
    """
    if advertisements_map is None:
        advertisements_map = {}
    
    # 计算每个商品的排序分数
    product_scores = []
    for product in products:
        advertisement = advertisements_map.get(product.id)
        score = calculate_ranking_score(product, advertisement)
        product_scores.append((product, score))
    
    # 按分数降序排序
    product_scores.sort(key=lambda x: x[1], reverse=True)
    
    return product_scores

def get_product_ranking_details(product, advertisement=None):
    """
    获取商品的详细排序信息
    
    Args:
        product: Product 对象
        advertisement: Advertisement 对象（可选）
    
    Returns:
        dict: 包含排序分数和各个因子的详细信息
    """
    # 计算各个因子
    budget_factor = 0
    if advertisement:
        budget_factor = min(advertisement.spent / MAX_BUDGET, 1.0)
    
    conversion_rate = product.get_conversion_rate()
    
    ranking_score = calculate_ranking_score(product, advertisement)
    
    return {
        'product_id': product.id,
        'product_name': product.name,
        'ranking_score': round(ranking_score, 4),
        'budget_factor': round(budget_factor, 4),
        'budget_weight': BUDGET_WEIGHT,
        'budget_contribution': round(budget_factor * BUDGET_WEIGHT, 4),
        'conversion_rate': round(conversion_rate, 4),
        'conversion_weight': CONVERSION_WEIGHT,
        'conversion_contribution': round(conversion_rate * CONVERSION_WEIGHT, 4),
        'advertisement': {
            'spent': advertisement.spent if advertisement else 0,
            'budget': advertisement.budget if advertisement else 0,
            'status': advertisement.status if advertisement else 'no_ad'
        } if advertisement else None,
        'product_stats': {
            'total_clicks': product.total_clicks,
            'total_purchases': product.total_purchases,
        }
    }
