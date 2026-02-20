# BookSwap 开发指南

## 快速开始

### 一键启动（推荐）

```bash
./setup.sh
```

这个脚本会自动：
- 启动Docker服务（PostgreSQL、Redis、MinIO）
- 创建Python虚拟环境并安装依赖
- 运行数据库迁移
- 安装前端npm依赖

### 手动启动

#### 1. 启动基础服务

```bash
docker-compose up -d
```

#### 2. 后端开发

```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
alembic upgrade head
uvicorn app.main:app --reload
```

后端将运行在 http://localhost:8000

#### 3. 前端开发

```bash
cd frontend
npm install
npm run dev
```

前端将运行在 http://localhost:5173

## 项目结构

```
book-swap/
├── backend/                 # FastAPI后端
│   ├── app/
│   │   ├── api/            # API路由
│   │   │   └── v1/         # API v1版本
│   │   │       ├── auth.py      # 认证API
│   │   │       ├── users.py     # 用户API
│   │   │       ├── books.py     # 书籍API
│   │   │       ├── matching.py  # 匹配API
│   │   │       └── exchanges.py # 交换API
│   │   ├── core/           # 核心配置
│   │   │   ├── config.py        # 配置管理
│   │   │   ├── security.py      # 安全相关
│   │   │   └── database.py      # 数据库连接
│   │   ├── models/         # SQLAlchemy模型
│   │   │   ├── user.py          # 用户模型
│   │   │   ├── book.py          # 书籍模型
│   │   │   ├── exchange.py      # 交换模型
│   │   │   ├── point.py         # 积分模型
│   │   │   ├── wishlist.py      # 心愿单模型
│   │   │   ├── notification.py  # 通知模型
│   │   │   └── review.py        # 评价模型
│   │   ├── schemas/        # Pydantic模型
│   │   │   ├── user.py          # 用户schema
│   │   │   ├── book.py          # 书籍schema
│   │   │   ├── exchange.py      # 交换schema
│   │   │   └── common.py        # 通用schema
│   │   ├── services/       # 业务逻辑
│   │   │   ├── auth.py          # 认证服务
│   │   │   ├── book.py          # 书籍服务
│   │   │   ├── matching.py      # 匹配服务
│   │   │   └── exchange.py      # 交换服务
│   │   └── main.py         # 应用入口
│   ├── alembic/            # 数据库迁移
│   ├── tests/              # 测试
│   └── requirements.txt    # Python依赖
│
├── frontend/               # React前端
│   ├── src/
│   │   ├── components/    # React组件
│   │   │   └── ui/        # UI组件
│   │   ├── pages/         # 页面组件
│   │   │   ├── Login.tsx       # 登录页
│   │   │   ├── Register.tsx    # 注册页
│   │   │   └── Home.tsx        # 首页
│   │   ├── services/      # API服务
│   │   │   ├── authService.ts
│   │   │   ├── bookService.ts
│   │   │   └── exchangeService.ts
│   │   ├── store/         # Zustand状态管理
│   │   │   └── authStore.ts
│   │   ├── lib/           # 工具库
│   │   │   ├── api.ts          # Axios配置
│   │   │   └── utils.ts        # 工具函数
│   │   ├── App.tsx        # 应用入口
│   │   └── main.tsx       # React入口
│   └── package.json       # npm依赖
│
├── docker-compose.yml     # Docker编排
├── setup.sh              # 初始化脚本
└── README.md             # 项目说明
```

## 开发工作流

### 数据库迁移

创建新迁移：
```bash
cd backend
alembic revision --autogenerate -m "描述变更"
```

执行迁移：
```bash
alembic upgrade head
```

回滚迁移：
```bash
alembic downgrade -1
```

### API开发

1. 在 `app/models/` 创建数据模型
2. 在 `app/schemas/` 创建Pydantic模型
3. 在 `app/services/` 实现业务逻辑
4. 在 `app/api/v1/` 创建API路由
5. 在 `app/api/v1/router.py` 注册路由

### 前端开发

1. 在 `src/services/` 创建API服务
2. 在 `src/components/` 创建可复用组件
3. 在 `src/pages/` 创建页面组件
4. 在 `src/App.tsx` 配置路由

## 测试

### 后端测试

```bash
cd backend
pytest
```

### 前端测试

```bash
cd frontend
npm run test
```

## API文档

启动后端后访问：
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 环境变量

### 后端 (.env)

```env
DATABASE_URL=postgresql://bookswap:bookswap_dev_password@localhost:5432/bookswap
REDIS_URL=redis://localhost:6379/0
SECRET_KEY=your-secret-key-here
MINIO_ENDPOINT=localhost:9000
MINIO_ACCESS_KEY=minioadmin
MINIO_SECRET_KEY=minioadmin
```

### 前端 (.env)

```env
VITE_API_URL=http://localhost:8000/api/v1
```

## 常见问题

### 数据库连接失败

确保Docker服务正在运行：
```bash
docker-compose ps
```

重启服务：
```bash
docker-compose restart
```

### 端口被占用

修改 `docker-compose.yml` 中的端口映射

### 依赖安装失败

清除缓存重新安装：
```bash
# Python
rm -rf venv
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Node
rm -rf node_modules package-lock.json
npm install
```

## 代码规范

### Python

- 使用 Black 格式化代码
- 使用 Flake8 检查代码质量
- 使用 mypy 进行类型检查

```bash
black .
flake8 .
mypy .
```

### TypeScript/React

- 使用 ESLint 检查代码
- 遵循 React Hooks 规范

```bash
npm run lint
```

## Git工作流

1. 从 `main` 分支创建功能分支
2. 开发并提交代码
3. 创建 Pull Request
4. 代码审查
5. 合并到 `main`

## 部署

详见 [README.md](README.md) 的部署章节
