# API 完整文档

## 基础信息

**基础 URL**: `http://localhost:5000/api`

**超时时间**: 10 秒

**响应格式**: JSON

## 通用响应格式

### 成功响应

```json
{
  "success": true,
  "message": "Operation successful",
  "data": { /* 数据 */ }
}
```

### 错误响应

```json
{
  "success": false,
  "message": "Error description"
}
```

## HTTP 状态码

| 状态码 | 说明 |
|--------|------|
| 200 | 成功 |
| 201 | 创建成功 |
| 400 | 请求参数错误 |
| 404 | 资源未找到 |
| 500 | 服务器内部错误 |

## 商家接口

### 1. 获取所有商家

**请求**

```
GET /merchants
```

**响应**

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

### 2. 创建商家

**请求**

```
POST /merchants
Content-Type: application/json

{
  "name": "Apple Store",
  "contact": "support@apple.com"
}
```

**响应**

```json
{
  "success": true,
  "message": "Merchant created",
  "data": {
    "id": 1,
    "name": "Apple Store",
    "contact": "support@apple.com",
    "created_at": "2024-01-01T00:00:00"
  }
}
```

## 商品接口

### 1. 获取所有商品

**请求**

```
GET /products?page=1&limit=20
```

**参数**

| 参数 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| page | Integer | 1 | 页码 |
| limit | Integer | 20 | 每页数量 |

**响应**

```json
{
  "success": true,
  "data": [
    {
      "id": 1,
      "merchant_id": 1,
      "name": "Xbox 手柄",
      "price": 49.99,
      "image_url": "https://example.com/image.jpg",
      "description": "High-quality wireless controller",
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
  }
}
```

### 2. 搜索商品（**关键接口** - 返回按排序算法排序的结果）

**请求**

```
GET /products/search?keyword=手柄&page=1&limit=20&sort=rank
```

**参数**

| 参数 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| keyword | String | 空 | 搜索关键词 |
| page | Integer | 1 | 页码 |
| limit | Integer | 20 | 每页数量 |
| sort | String | rank | 排序方式 |

**sort 参数值**

| 值 | 说明 |
|----|------|
| rank | 推荐排序（基于排序算法：60%预算 + 40%转化率） |
| price_asc | 价格从低到高 |
| price_desc | 价格从高到低 |
| clicks | 按点击量降序 |
| purchases | 按购买量降序 |

**响应**

```json
{
  "success": true,
  "data": [
    {
      "id": 1,
      "merchant_id": 1,
      "name": "Xbox 手柄",
      "price": 49.99,
      "image_url": "https://example.com/image.jpg",
      "description": "High-quality wireless controller",
      "total_clicks": 1000,
      "total_purchases": 100,
      "created_at": "2024-01-01T00:00:00"
    },
    {
      "id": 2,
      "merchant_id": 1,
      "name": "PS5 手柄",
      "price": 64.99,
      "image_url": "https://example.com/image2.jpg",
      "description": "DualSense wireless controller",
      "total_clicks": 800,
      "total_purchases": 80,
      "created_at": "2024-01-02T00:00:00"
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

### 3. 获取推荐商品

**请求**

```
GET /products/recommended?limit=10
```

**参数**

| 参数 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| limit | Integer | 10 | 返回数量 |

**响应**

```json
{
  "success": true,
  "data": [ /* 商品列表 */ ]
}
```

### 4. 创建商品

**请求**

```
POST /products
Content-Type: application/json

{
  "merchant_id": 1,
  "name": "Xbox 手柄",
  "price": 49.99,
  "image_url": "https://example.com/image.jpg",
  "description": "High-quality wireless controller"
}
```

**必填字段**

- merchant_id
- name
- price

**可选字段**

- image_url
- description

### 5. 获取单个商品详情

**请求**

```
GET /products/{id}
```

**响应**

```json
{
  "success": true,
  "data": {
    "id": 1,
    "merchant_id": 1,
    "name": "Xbox 手柄",
    "price": 49.99,
    "image_url": "https://example.com/image.jpg",
    "description": "High-quality wireless controller",
    "total_clicks": 1000,
    "total_purchases": 100,
    "created_at": "2024-01-01T00:00:00",
    "merchant": {
      "id": 1,
      "name": "Apple Store",
      "contact": "support@apple.com",
      "created_at": "2024-01-01T00:00:00"
    }
  },
  "ranking_details": {
    "product_id": 1,
    "product_name": "Xbox 手柄",
    "ranking_score": 0.52,
    "budget_factor": 0.6,
    "budget_weight": 0.6,
    "budget_contribution": 0.36,
    "conversion_rate": 0.4,
    "conversion_weight": 0.4,
    "conversion_contribution": 0.16,
    "advertisement": {
      "spent": 6000,
      "budget": 10000,
      "status": "active"
    },
    "product_stats": {
      "total_clicks": 1000,
      "total_purchases": 100
    }
  }
}
```

## 点击记录接口

### 记录商品点击

**请求**

```
POST /products/{id}/click
Content-Type: application/json

{
  "user_id": "user123"  // 可选
}
```

**响应**

```json
{
  "success": true,
  "message": "Click recorded",
  "data": {
    "id": 1,
    "product_id": 1,
    "user_id": "user123",
    "ip_address": "192.168.1.1",
    "timestamp": "2024-01-01T12:00:00"
  }
}
```

## 购买记录接口

### 记录商品购买

**请求**

```
POST /products/{id}/purchase
Content-Type: application/json

{
  "user_id": "user123",  // 可选
  "amount": 49.99,       // 必填
  "quantity": 1          // 可选，默认1
}
```

**响应**

```json
{
  "success": true,
  "message": "Purchase recorded",
  "data": {
    "id": 1,
    "product_id": 1,
    "user_id": "user123",
    "amount": 49.99,
    "quantity": 1,
    "timestamp": "2024-01-01T12:00:00"
  }
}
```

## 广告投放接口

### 1. 获取所有广告投放

**请求**

```
GET /advertisements?page=1&limit=20
```

**参数**

| 参数 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| page | Integer | 1 | 页码 |
| limit | Integer | 20 | 每页数量 |

### 2. 创建广告投放

**请求**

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

**必填字段**

- merchant_id
- product_id
- budget

**可选字段**

- status（默认：active）
- end_date

**status 可选值**

- active（进行中）
- paused（暂停）
- finished（已完成）

### 3. 获取单个广告投放

**请求**

```
GET /advertisements/{id}
```

### 4. 更新广告投放

**请求**

```
PUT /advertisements/{id}
Content-Type: application/json

{
  "budget": 6000,
  "spent": 3000,
  "status": "active",
  "end_date": "2024-12-31"
}
```

## 统计接口

### 1. 获取商品统计

**请求**

```
GET /statistics/product/{id}
```

**响应**

```json
{
  "success": true,
  "data": {
    "product": { /* 商品信息 */ },
    "ranking_details": {
      "product_id": 1,
      "product_name": "Xbox 手柄",
      "ranking_score": 0.52,
      "budget_factor": 0.6,
      "budget_contribution": 0.36,
      "conversion_rate": 0.4,
      "conversion_contribution": 0.16
    },
    "conversion_rate": 0.4
  }
}
```

### 2. 获取排名（**重要** - 基于排序算法）

**请求**

```
GET /statistics/rankings?limit=20
```

**参数**

| 参数 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| limit | Integer | 20 | 返回商品数量 |

**响应**

```json
{
  "success": true,
  "data": [
    {
      "rank": 1,
      "product_id": 1,
      "product_name": "Xbox 手柄",
      "ranking_score": 0.52,
      "budget_factor": 0.6,
      "budget_weight": 0.6,
      "budget_contribution": 0.36,
      "conversion_rate": 0.4,
      "conversion_weight": 0.4,
      "conversion_contribution": 0.16,
      "advertisement": {
        "spent": 6000,
        "budget": 10000,
        "status": "active"
      },
      "product_stats": {
        "total_clicks": 1000,
        "total_purchases": 100
      }
    },
    {
      "rank": 2,
      "product_id": 2,
      "product_name": "PS5 手柄",
      "ranking_score": 0.48,
      "budget_factor": 0.5,
      "budget_contribution": 0.3,
      "conversion_rate": 0.35,
      "conversion_contribution": 0.14,
      "advertisement": {
        "spent": 5000,
        "budget": 10000,
        "status": "active"
      },
      "product_stats": {
        "total_clicks": 800,
        "total_purchases": 80
      }
    }
  ]
}
```

## 健康检查

### 检查 API 健康状态

**请求**

```
GET /health
```

**响应**

```json
{
  "success": true,
  "message": "API is healthy",
  "timestamp": "2024-01-01T12:00:00"
}
```

## 排序算法说明

### 公式

```
排序分 = (已投放预算 / 最大预算) × 60% + 转化率 × 40%
```

### 计算示例

**商品 A**：
- 已投放预算：6000（最大预算 10000）
- 点击数：100，购买数：40
- 转化率：40% = 0.4
- 排序分 = (6000 / 10000) × 0.6 + 0.4 × 0.4 = 0.36 + 0.16 = **0.52**

**商品 B**：
- 已投放预算：3000
- 点击数：50，购买数：15
- 转化率：30% = 0.3
- 排序分 = (3000 / 10000) × 0.6 + 0.3 × 0.4 = 0.18 + 0.12 = **0.30**

**结论**：商品 A 排序分更高（0.52 > 0.30），排名更靠前。

## 错误处理

### 常见错误

#### 400 Bad Request

```json
{
  "success": false,
  "message": "Missing required field: name"
}
```

#### 404 Not Found

```json
{
  "success": false,
  "message": "Product not found"
}
```

#### 500 Internal Server Error

```json
{
  "success": false,
  "message": "Internal server error"
}
```

## 速率限制

当前无速率限制，但建议客户端实现合理的请求间隔。

## 版本

当前 API 版本：**v1**

## 许可证

MIT
