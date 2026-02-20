#!/bin/bash

API_URL="http://localhost:8000/api/v1"
TOKEN=""

echo "========================================="
echo "BookSwap API 测试"
echo "========================================="

# 1. 测试注册
echo -e "\n[1] 测试注册 POST /auth/register"
REGISTER_RESPONSE=$(curl -s -X POST "$API_URL/auth/register" \
  -H "Content-Type: application/json" \
  -d '{"username":"apitest","email":"apitest@example.com","password":"test123456"}')
echo "$REGISTER_RESPONSE" | python3 -m json.tool 2>/dev/null || echo "$REGISTER_RESPONSE"

# 提取token
TOKEN=$(echo "$REGISTER_RESPONSE" | python3 -c "import sys, json; print(json.load(sys.stdin)['access_token'])" 2>/dev/null)

if [ -z "$TOKEN" ]; then
  echo "❌ 注册失败，无法获取token"
  exit 1
fi
echo "✅ 注册成功，获得token"

# 2. 测试登录
echo -e "\n[2] 测试登录 POST /auth/login"
LOGIN_RESPONSE=$(curl -s -X POST "$API_URL/auth/login" \
  -H "Content-Type: application/json" \
  -d '{"username":"apitest","password":"test123456"}')
echo "$LOGIN_RESPONSE" | python3 -m json.tool 2>/dev/null || echo "$LOGIN_RESPONSE"

# 3. 测试获取当前用户信息
echo -e "\n[3] 测试获取当前用户 GET /users/me"
curl -s -X GET "$API_URL/users/me" \
  -H "Authorization: Bearer $TOKEN" | python3 -m json.tool

# 4. 测试创建书籍
echo -e "\n[4] 测试创建书籍 POST /books"
BOOK_RESPONSE=$(curl -s -X POST "$API_URL/books" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "测试书籍",
    "author": "测试作者",
    "isbn": "9787111111111",
    "category": "技术",
    "condition": "good",
    "original_price": 59.00,
    "description": "这是一本测试书籍"
  }')
echo "$BOOK_RESPONSE" | python3 -m json.tool

BOOK_ID=$(echo "$BOOK_RESPONSE" | python3 -c "import sys, json; print(json.load(sys.stdin)['id'])" 2>/dev/null)

if [ -z "$BOOK_ID" ]; then
  echo "❌ 创建书籍失败"
else
  echo "✅ 创建书籍成功，ID: $BOOK_ID"
fi

# 5. 测试获取书籍列表
echo -e "\n[5] 测试获取书籍列表 GET /books"
curl -s -X GET "$API_URL/books?page=1&page_size=10" | python3 -m json.tool

# 6. 测试获取单本书籍
if [ ! -z "$BOOK_ID" ]; then
  echo -e "\n[6] 测试获取书籍详情 GET /books/{id}"
  curl -s -X GET "$API_URL/books/$BOOK_ID" | python3 -m json.tool
fi

# 7. 测试获取推荐
if [ ! -z "$BOOK_ID" ]; then
  echo -e "\n[7] 测试获取匹配推荐 GET /matching/recommendations"
  curl -s -X GET "$API_URL/matching/recommendations?book_id=$BOOK_ID&limit=5" \
    -H "Authorization: Bearer $TOKEN" | python3 -m json.tool
fi

# 8. 测试获取交换列表
echo -e "\n[8] 测试获取交换列表 GET /exchanges"
curl -s -X GET "$API_URL/exchanges?page=1&page_size=10" \
  -H "Authorization: Bearer $TOKEN" | python3 -m json.tool

# 9. 测试用户统计
echo -e "\n[9] 测试用户统计 GET /users/me/statistics"
curl -s -X GET "$API_URL/users/me/statistics" \
  -H "Authorization: Bearer $TOKEN" | python3 -m json.tool

echo -e "\n========================================="
echo "API 测试完成"
echo "========================================="
