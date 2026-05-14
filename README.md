# 广告投放与预算管理系统

一个全栈的广告投放与预算管理模块，基于 React + Python Flask + MySQL 构建。

## 📋 项目概述

### 核心功能
- **智能商品排序**：基于广告预算（60%）和历史转化率（40%）的动态排序
- **图一 - 推荐页**：展示推荐分类和搜索栏
- **图二 - 搜索结果页**：显示根据算法排序的商品列表
- **广告投放管理**：商家可设置投放预算
- **数据统计**：记录点击量、购买率等数据

## 🛠 技术栈

- **前端**：React 18, Axios, React Router
- **后端**：Python 3.8+, Flask, SQLAlchemy, MySQL
- **数据库**：MySQL 5.7+

## 📁 项目结构

```
Cherry-s-api-ad/
├── backend/
│   ├── app.py                 # Flask 应用入口
│   ├── config.py              # 配置文件
│   ├── models.py              # 数据库模型
│   ├── routes.py              # API 路由
│   ├── algorithms.py          # 排序算法
│   ├── requirements.txt        # Python 依赖
│   └── README.md              # 后端文档
├── frontend/
│   ├── src/
│   │   ├── components/        # React 组件
│   │   ├── pages/             # 页面
│   │   ├── api/               # API 调用
│   │   ├── styles/            # 样式文件
│   │   └── App.jsx
│   ├── package.json
│   └── README.md              # 前端文档
├── docs/
│   └── API.md                 # API 文档
├── .gitignore
└── README.md
```

## 🎯 排序算法

### 公式
```
排序分 = (已投放预算 / 最大预算) × 60% + 转化率 × 40%
```

### 权重分配
| 因素 | 权重 | 说明 |
|------|------|------|
| 广告预算 | 60% | 鼓励商家投放更多预算 |
| 历史转化率 | 40% | 保证用户体验和商品质量 |

## 🚀 快速开始

### 后端启动

```bash
# 1. 进入后端目录
cd backend

# 2. 创建虚拟环境
python -m venv venv

# 3. 激活虚拟环境
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate

# 4. 安装依赖
pip install -r requirements.txt

# 5. 修改 config.py 中的数据库配置
# 配置你的 MySQL 连接信息

# 6. 启动应用
python app.py
```

后端服务器运行在 `http://localhost:5000`

### 前端启动

```bash
# 1. 进入前端目录
cd frontend

# 2. 安装依赖
npm install

# 3. 创建环境配置
echo "REACT_APP_API_URL=http://localhost:5000/api" > .env.local

# 4. 启动开发服务器
npm start
```

前端应用运行在 `http://localhost:3000`

## 📊 数据库模型

### Merchant（商家表）
- `id`: 商家 ID
- `name`: 商家名称
- `contact`: 联系方式
- `created_at`: 创建时间

### Product（商品表）
- `id`: 商品 ID
- `merchant_id`: 商家 ID
- `name`: 商品名称
- `price`: 价格
- `image_url`: 图片 URL
- `description`: 描述
- `total_clicks`: 总点击数
- `total_purchases`: 总购买数
- `created_at`: 创建时间

### Advertisement（广告投放表）
- `id`: 广告 ID
- `merchant_id`: 商家 ID
- `product_id`: 商品 ID
- `budget`: 总预算
- `spent`: 已花费
- `status`: 投放状态
- `start_date`: 开始日期
- `end_date`: 结束日期

### ProductClick（点击记录表）
- `id`: 记录 ID
- `product_id`: 商品 ID
- `user_id`: 用户 ID
- `timestamp`: 点击时间

### Purchase（购买记录表）
- `id`: 记录 ID
- `product_id`: 商品 ID
- `user_id`: 用户 ID
- `amount`: 购买金额
- `timestamp`: 购买时间

## 📡 API 接口

详见 `docs/API.md`

### 主要接口

**搜索商品**
```
GET /api/products/search?keyword=手柄&page=1&limit=20
```
返回根据排序算法排序的商品列表

**获取推荐商品**
```
GET /api/products/recommended?limit=10
```
返回推荐商品列表

**记录点击**
```
POST /api/products/{id}/click
```

**记录购买**
```
POST /api/products/{id}/purchase
```

**创建广告投放**
```
POST /api/advertisements
```

## 📝 文件说明

### backend/algorithms.py
包含排序算法的核心实现，计算每个商品的排序分数。

### backend/models.py
定义所有数据库模型，使用 SQLAlchemy ORM。

### backend/routes.py
定义所有 API 路由和业务逻辑。

### frontend/src/api/index.js
封装所有 API 调用，方便前端组件使用。

## 🔧 配置

编辑 `backend/config.py` 修改配置：

```python
# 数据库连接
SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://user:password@localhost:3306/ad_system'

# 排序权重
BUDGET_WEIGHT = 0.6
CONVERSION_WEIGHT = 0.4

# 最大预算（用于标准化）
MAX_BUDGET = 10000
```

## 📱 页面功能

### HomePage（图一）
- 展示推荐分类
- 搜索栏
- 快速导航

### SearchResultPage（图二）
- 商品列表展示
- 左侧过滤面板
- 排序选项
- 分页功能
- 展示商品图片、价格、评分等信息

### ProductDetailPage
- 完整商品信息
- 排序分数详解
- 购买功能
- 相关商品推荐

## 🐛 故障排除

### 数据库连接错误
检查 `backend/config.py` 中的 MySQL 连接信息是否正确。

### CORS 错误
确保后端已配置 CORS，允许前端跨域请求。

### 前端无法连接后端
检查 `frontend/.env.local` 中的 `REACT_APP_API_URL` 是否正确。

## 📚 相关文档

- [后端文档](./backend/README.md)
- [前端文档](./frontend/README.md)
- [API 文档](./docs/API.md)

## 📄 许可证

MIT
