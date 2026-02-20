#!/bin/bash

echo "🚀 BookSwap 项目初始化脚本"
echo "================================"

# 检查Docker是否运行
if ! docker info > /dev/null 2>&1; then
    echo "❌ Docker未运行，请先启动Docker"
    exit 1
fi

echo "✅ Docker已运行"

# 启动数据库服务
echo ""
echo "📦 启动数据库服务..."
docker-compose up -d

echo "⏳ 等待数据库启动..."
sleep 5

# 后端设置
echo ""
echo "🔧 设置后端..."
cd backend

if [ ! -d "venv" ]; then
    echo "创建Python虚拟环境..."
    python3 -m venv venv
fi

echo "激活虚拟环境并安装依赖..."
source venv/bin/activate
pip install -r requirements.txt

echo "运行数据库迁移..."
alembic upgrade head

echo "✅ 后端设置完成"

cd ..

# 前端设置
echo ""
echo "🎨 设置前端..."
cd frontend

if [ ! -d "node_modules" ]; then
    echo "安装npm依赖..."
    npm install
fi

echo "✅ 前端设置完成"

cd ..

echo ""
echo "================================"
echo "✅ 项目初始化完成！"
echo ""
echo "📝 下一步："
echo "1. 启动后端: cd backend && source venv/bin/activate && uvicorn app.main:app --reload"
echo "2. 启动前端: cd frontend && npm run dev"
echo "3. 访问应用: http://localhost:5173"
echo "4. API文档: http://localhost:8000/docs"
echo ""
