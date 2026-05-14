# 后端 API 文档

## 概述

这是广告投放与预算管理系统的后端服务，基于 Python Flask 框架构建。

## 技术栈

- Python 3.8+
- Flask 2.3.2
- SQLAlchemy 2.0.19
- PyMySQL 1.1.0
- Flask-CORS 4.0.0

## 安装

### 1. 创建虚拟环境

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 配置数据库

编辑 `config.py`，修改数据库连接信息：

```python
DB_USER = 'root'              # MySQL 用户名
DB_PASSWORD = 'password'      # MySQL 密码
DB_HOST = 'localhost'         # MySQL 主机
DB_PORT = '3306'              # MySQL 端口
DB_NAME = 'ad_system'         # 数据库名
```

### 4. 启动应用

```bash
python app.py
```

服务器将在 `http://localhost:5000` 启动

## 项目结构

```
backend/
├── app.py              # Flask 应用入口
├── config.py           # 配置文件
├── models.py           # 数据库模型
├── routes.py           # API 路由
├── algorithms.py       # 排序算法
├── requirements.txt    # 依赖
└── README.md          # 本文件
```

## 数据库模型

### Merchant（商家）

| 字段 | 类型 | 说明 |
|------|------|------|
| id | Integer | 主键 |
| name | String(255) | 商家名称（唯一） |
| contact | String(255) | 联系方式 |
| created_at | DateTime | 创建时间 |

### Product（商品）

| 字段 | 类型 | 说明 |
|------|------|------|
| id | Integer | 主键 |
| merchant_id | Integer | 商家 ID（外键） |
| name | String(255) | 商品名称 |
| price | Float | 价格 |
| image_url | String(512) | 图片 URL |
| description | Text | 描述 |
| total_clicks | Integer | 总点击数 |
| total_purchases | Integer | 总购买数 |
| created_at | DateTime | 创建时间 |

### Advertisement（广告投放）

| 字段 | 类型 | 说明 |
|------|------|------|
| id | Integer | 主键 |
| merchant_id | Integer | 商家 ID（外键） |
| product_id | Integer | 商品 ID（外键） |
| budget | Float | 总预算 |
| spent | Float | 已花费 |
| status | String(50) | 状态（active/paused/finished） |
| start_date | DateTime | 开始日期 |
| end_date | DateTime | 结束日期 |
| created_at | DateTime | 创建时间 |

### ProductClick（点击记录）

| 字段 | 类型 | 说明 |
|------|------|------|
| id | Integer | 主键 |
| product_id | Integer | 商品 ID（外键） |
| user_id | String(255) | 用户 ID |
| ip_address | String(45) | IP 地址 |
| timestamp | DateTime | 点击时间 |

### Purchase（购买记录）

| 字段 | 类型 | 说明 |
|------|------|------|
| id | Integer | 主键 |
| product_id | Integer | 商品 ID（外键） |
| user_id | String(255) | 用户 ID |
| amount | Float | 购买金额 |
| quantity | Integer | 购买数量 |
| timestamp | DateTime | 购买时间 |

## 排序算法

### 公式

```
排序分 = (已��放预算 / 最大预算) × 60% + 转化率 × 40%
```

### 说明

- **广告预算因子（60%）**：已花费的预算占最大预算的比例
- **转化率因子（40%）**：购买数 / 点击数
- **最大预算**：默认为 10000（可在 config.py 修改）

### 示例

假设有两个商品 A 和 B：

**商品 A**：
- 已投放预算：6000（最大预算 10000）
- 点击数：100，购买数：40
- 转化率：40% = 0.4
- 排序分 = (6000 / 10000) × 0.6 + 0.4 × 0.4 = 0.36 + 0.16 = **0.52**

**商品 B**：
- 已投放预算：3000（最大预算 10000）
- 点击数：50，购买数：15
- 转化率：30% = 0.3
- 排序分 = (3000 / 10000) × 0.6 + 0.3 × 0.4 = 0.18 + 0.12 = **0.30**

结果：商品 A 排序分更高（0.52 > 0.30），所以商品 A 会排在商品 B 前面。

## API 接口

### 基础 URL

```
http://localhost:5000/api
```

### 商家接口

#### 获取所有商家

```
GET /merchants
```

**响应示例**：
```json
{
  "success": true,
  "data": [
    {
      "id": 1,
      "name": "Apple Store",
      "contact": "support@apple.com",
      "created_at": "2024-01-01T00:00:00"
    }
  ]
}
```

#### 创建商家

```
POST /merchants
Content-Type: application/json

{
  "name": "Apple Store",
  "contact": "support@apple.com"
}
```

### 商品接口

#### 获取所有商品

```
GET /products?page=1&limit=20
```

#### 搜索商品（带排序）

```
GET /products/search?keyword=手柄&page=1&limit=20&sort=rank
```

**Query 参数**：
- `keyword`：搜索关键词
- `page`：页码（默认 1）
- `limit`：每页数量（默认 20）
- `sort`：排序方式（rank/price_asc/price_desc/clicks/purchases）

**响应示例**：
```json
{
  "success": true,
  "data": [
    {
      "id": 1,
      "merchant_id": 1,
      "name": "Xbox 手柄",
      "price": 49.99,
      "image_url": "https://...",
      "total_clicks": 1000,
      "total_purchases": 100,
      "created_at": "2024-01-01T00:00:00"
    }
  ],
  "pagination": {
    "page": 1,
    "limit": 20,
    "total": 228,
    "pages": 12
  },
  "search": {
    "keyword": "手柄",
    "sort": "rank"
  }
}
```

#### 获取推荐商品

```
GET /products/recommended?limit=10
```

#### 创建商品

```
POST /products
Content-Type: application/json

{
  "merchant_id": 1,
  "name": "Xbox 手柄",
  "price": 49.99,
  "image_url": "https://...",
  "description": "High-quality wireless controller"
}
```

#### 获取单个商品

```
GET /products/{id}
```

### 点击记录接口

#### 记录商品点击

```
POST /products/{id}/click
Content-Type: application/json

{
  "user_id": "user123"  # 可选
}
```

### 购买记录接口

#### 记录商品购买

```
POST /products/{id}/purchase
Content-Type: application/json

{
  "user_id": "user123",
  "amount": 49.99,
  "quantity": 1
}
```

### 广告投放接口

#### 获取所有广告投放

```
GET /advertisements?page=1&limit=20
```

#### 创建广告投放

```
POST /advertisements
Content-Type: application/json

{
  "merchant_id": 1,
  "product_id": 1,
  "budget": 5000,
  "status": "active",
  "end_date": "2024-12-31"
}
```

#### 获取单个广告投放

```
GET /advertisements/{id}
```

#### 更新广告投放

```
PUT /advertisements/{id}
Content-Type: application/json

{
  "budget": 6000,
  "spent": 3000,
  "status": "active"
}
```

### 统计接口

#### 获取商品统计

```
GET /statistics/product/{id}
```

**响应示例**：
```json
{
  "success": true,
  "data": {
    "product": { /* 商品信息 */ },
    "ranking_details": {
      "product_id": 1,
      "ranking_score": 0.52,
      "budget_factor": 0.6,
      "budget_weight": 0.6,
      "budget_contribution": 0.36,
      "conversion_rate": 0.4,
      "conversion_weight": 0.4,
      "conversion_contribution": 0.16
    },
    "conversion_rate": 0.4
  }
}
```

#### 获取排名

```
GET /statistics/rankings?limit=20
```

返回按排序算法排序的商品排名列表。

### 健康检查

```
GET /health
```

## 错误处理

### 错误响应格式

```json
{
  "success": false,
  "message": "Error description"
}
```

### 常见错误码

| 状态码 | 说明 |
|--------|------|
| 200 | 成功 |
| 201 | 创建成功 |
| 400 | 请求参数错误 |
| 404 | 资源未找到 |
| 500 | 服务器内部错误 |

## 配置说明

### config.py

```python
# 数据库连接
DB_USER = 'root'
DB_PASSWORD = ''
DB_HOST = 'localhost'
DB_PORT = '3306'
DB_NAME = 'ad_system'

# 排序算法权重
BUDGET_WEIGHT = 0.6          # 广告预算权重
CONVERSION_WEIGHT = 0.4      # 转化率权重
MAX_BUDGET = 10000           # 最大预算

# 分页配置
DEFAULT_PAGE_SIZE = 20
MAX_PAGE_SIZE = 100
```

## 开发指南

### 添加新的 API 接口

1. 在 `routes.py` 中添加新的路由函数
2. 使用 `@api.route()` 装饰器定义路由
3. 返回 JSON 响应

示例：

```python
@api.route('/custom-endpoint', methods=['GET'])
def custom_endpoint():
    return jsonify({
        'success': True,
        'data': {}
    })
```

### 修改排序算法

编辑 `algorithms.py` 中的 `calculate_ranking_score()` 函数。

### 修改数据库模型

1. 编辑 `models.py`
2. 删除旧的数据库（或迁移）
3. 重启应用（会自动创建新表）

## 常见问题

### Q: 如何修改排序权重？

A: 编辑 `config.py` 中的 `BUDGET_WEIGHT` 和 `CONVERSION_WEIGHT`，确保两者之和为 1.0。

### Q: 如何添加新的排序因子？

A: 编辑 `algorithms.py` 中的 `calculate_ranking_score()` 函数，添加新的因子计算逻辑。

### Q: 数据库连接失败怎么办？

A: 检查 `config.py` 中的数据库配置，确保 MySQL 服务正在运行。

## 许可证

MIT
