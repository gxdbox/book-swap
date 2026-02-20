# BookSwap - 二手书交换平台

让每本书找到下一个读者 📚

## 项目简介

BookSwap是一个智能二手书交换平台，通过AI匹配算法和积分系统，让用户轻松交换闲置书籍。

### 核心功能

- 📖 **智能匹配**: AI推荐算法，30秒找到合适的交换对象
- 💎 **积分系统**: 灵活的积分交换，打破一对一限制
- ✅ **品相保证**: 标准化品相体系，7天无理由退换
- ⚡ **极简流程**: 10分钟完成交换，从扫码到上门取件
- 🌍 **同城优先**: 智能地理位置匹配，降低物流成本
- 👥 **书友社区**: 读书笔记分享，认识志同道合的书友

## 技术栈

### 后端
- **框架**: FastAPI (Python 3.11+)
- **数据库**: PostgreSQL 15
- **缓存**: Redis 7
- **ORM**: SQLAlchemy 2.0
- **认证**: JWT

### 前端
- **框架**: React 18 + TypeScript
- **构建**: Vite
- **样式**: TailwindCSS
- **组件**: shadcn/ui
- **状态**: Zustand

### 基础设施
- **容器化**: Docker + Docker Compose
- **对象存储**: MinIO (开发) / S3 (生产)
- **部署**: Vercel (前端) + Railway (后端)

## 快速开始

### 前置要求

- Node.js 18+
- Python 3.11+
- Docker & Docker Compose

### 安装步骤

1. **克隆项目**
```bash
git clone <repository-url>
cd book-swap
```

2. **启动开发环境**
```bash
docker-compose up -d
```

3. **安装后端依赖**
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

4. **运行数据库迁移**
```bash
alembic upgrade head
```

5. **启动后端服务**
```bash
uvicorn app.main:app --reload
```

6. **安装前端依赖**
```bash
cd frontend
npm install
```

7. **启动前端服务**
```bash
npm run dev
```

8. **访问应用**
- 前端: http://localhost:5173
- 后端API: http://localhost:8000
- API文档: http://localhost:8000/docs

## 项目结构

```
book-swap/
├── backend/                 # 后端服务
│   ├── app/
│   │   ├── api/            # API路由
│   │   ├── core/           # 核心配置
│   │   ├── models/         # 数据库模型
│   │   ├── schemas/        # Pydantic模型
│   │   ├── services/       # 业务逻辑
│   │   └── utils/          # 工具函数
│   ├── alembic/            # 数据库迁移
│   ├── tests/              # 测试
│   └── requirements.txt    # Python依赖
├── frontend/               # 前端应用
│   ├── src/
│   │   ├── components/    # React组件
│   │   ├── pages/         # 页面
│   │   ├── hooks/         # 自定义Hooks
│   │   ├── services/      # API服务
│   │   ├── store/         # 状态管理
│   │   └── utils/         # 工具函数
│   └── package.json       # Node依赖
├── docker-compose.yml     # Docker编排
└── docs/                  # 文档
```

## 开发指南

### 后端开发

```bash
cd backend
source venv/bin/activate
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 前端开发

```bash
cd frontend
npm run dev
```

### 数据库迁移

```bash
# 创建新迁移
alembic revision --autogenerate -m "描述"

# 执行迁移
alembic upgrade head

# 回滚迁移
alembic downgrade -1
```

### 运行测试

```bash
# 后端测试
cd backend
pytest

# 前端测试
cd frontend
npm run test
```

## API文档

启动后端服务后访问:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 环境变量

### 后端 (.env)

```env
DATABASE_URL=postgresql://bookswap:password@localhost:5432/bookswap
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

## 部署

### Docker部署

```bash
docker-compose -f docker-compose.prod.yml up -d
```

### 生产环境

详见 [部署文档](docs/deployment.md)

## 贡献指南

欢迎贡献！请查看 [贡献指南](CONTRIBUTING.md)

## 许可证

MIT License

## 联系方式

- 项目主页: https://github.com/your-org/book-swap
- 问题反馈: https://github.com/your-org/book-swap/issues

---

**Made with ❤️ by BookSwap Team**
