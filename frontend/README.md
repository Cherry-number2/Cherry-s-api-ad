# 前端应用

## 概述

这是广告投放与预算管理系统的前端应用，基于 React 18 构建。

## 技术栈

- React 18.2.0
- React Router 6.14.2
- Axios 1.4.0
- CSS3

## 安装

### 1. 安装依赖

```bash
npm install
```

### 2. 创建环境配置

创建 `.env.local` 文件：

```bash
echo "REACT_APP_API_URL=http://localhost:5000/api" > .env.local
```

### 3. 启动开发服务器

```bash
npm start
```

应用将在 `http://localhost:3000` 打开。

## 项目结构

```
frontend/
├── src/
│   ├── components/         # React 组件
│   │   ├── SearchBar.jsx
│   │   ├── ProductCard.jsx
│   │   ├── ProductList.jsx
│   │   └── FilterPanel.jsx
│   ├── pages/              # 页面
│   │   ├── HomePage.jsx
│   │   ├── SearchResultPage.jsx
│   │   └── ProductDetailPage.jsx
│   ├── api/                # API 调用模块
│   │   └── index.js
│   ├── styles/             # 样式文件
│   │   ├── App.css
│   │   ├── HomePage.css
│   │   └── SearchResultPage.css
│   ├── App.jsx             # 主应用
│   └── index.js            # 入口文件
├── public/                 # 静态资源
├── package.json
└── README.md
```

## 页面说明

### HomePage（首页）

对应设计图中的**图一**，包含：

- **推荐分类卡片**：展示多个分类，每个分类包含推荐商品
- **搜索栏**：支持搜索商品
- **快速导航**：快速访问不同分类

### SearchResultPage（搜索结果页）

对应设计图中的**图二**，包含：

- **左侧过滤面板**：按品牌、价格、评分等筛选
- **右侧商品列表**：展示搜索结果，按排序算法排序
- **商品卡片**：显示商品图片、名称、价格、评分等
- **排序选项**：支持按推荐、价格、热销等排序
- **分页**：分页展示结果

### ProductDetailPage（商品详情页）

显示单个商品的详细信息，包括：

- **商品信息**：名称、描述、价格等
- **排序算法详解**：显示排序分数及各因子贡献度
- **购买按钮**：支持直接购买
- **相关推荐**：推荐相关商品

## 核心组件

### SearchBar

搜索栏组件，支持：

- 关键词输入
- 搜索提交
- 搜索建议（可选）

### ProductCard

商品卡片组件，显示：

- 商品图片
- 商品名称
- 价格
- 评分（点击数/购买数）
- 操作按钮（详情、购买等）

### ProductList

商品列表容器，显示多个商品卡片，支持：

- 网格/列表视图切换
- 排序
- 分页

### FilterPanel

左侧过滤面板，支持：

- 品牌过滤
- 价格范围过滤
- 评分过滤
- 优惠活动过滤

## API 调用

所有 API 调用通过 `src/api/index.js` 进行，使用 Axios 库。

### 示例

```javascript
import { productAPI } from '../api';

// 搜索商品
const results = await productAPI.search('手柄', 1, 20, 'rank');

// 获取单个商品
const product = await productAPI.getById(1);

// 记录点击
await productAPI.recordClick(1);

// 记录购买
await productAPI.recordPurchase(1, { amount: 49.99, quantity: 1 });
```

## 样式指南

### 颜色

- 主色：#FF9900（Orange）
- 辅助色：#146EB4（Blue）
- 文字色：#111111（Black）
- 边框色：#DDDDDD（Light Gray）

### 排版

- 字体：-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif
- 标题：24px, Bold
- 正文：14px, Regular
- 小文字：12px, Light

## 功能特性

### 搜索功能

- 支持关键词搜索
- 实时搜索建议（可选）
- 搜索历史记录（可选）

### 排序功能

- **推荐排序**：基于排序算法的动态排序
- **价格排序**：价格从低到高 / 从高到低
- **热销排序**：按购买量排序
- **热度排序**：按点击量排序

### 过滤功能

- 品牌多选
- 价格范围选择
- 评分过滤
- 促销活动过滤

### 收藏功能（可选）

- 收藏商品
- 收藏夹管理
- 与账户同步

## 状态管理

当前使用 React State 和 Context API 进行状态管理。

如需扩展，可考虑使用 Redux 或 Zustand。

## 路由配置

```javascript
// App.jsx
<Routes>
  <Route path="/" element={<HomePage />} />
  <Route path="/search" element={<SearchResultPage />} />
  <Route path="/product/:id" element={<ProductDetailPage />} />
</Routes>
```

## 常见问题

### Q: 如何修改 API 地址？

A: 编辑 `.env.local` 文件中的 `REACT_APP_API_URL`。

### Q: 如何添加新的页面？

A: 
1. 在 `src/pages/` 中创建新的 JSX 文件
2. 在 `App.jsx` 中添加路由
3. 导入并使用

### Q: 如何添加样式？

A: 在 `src/styles/` 中创建 CSS 文件，然后在组件中导入。

## 构建部署

### 构建生产版本

```bash
npm run build
```

### 部署

构建后，`build/` 目录包含可部署的静态文件。

## 浏览器兼容性

- Chrome（最新版本）
- Firefox（最新版本）
- Safari（最新版本）
- Edge（最新版本）

## 许可证

MIT
